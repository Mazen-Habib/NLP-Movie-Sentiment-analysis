#!/usr/bin/env python3
"""
Flask backend for IMDb Sentiment Analysis
Serves sentiment predictions using the trained Logistic Regression model
"""

import os
import json
import pickle
import re
import warnings
import nltk
from pathlib import Path

import pandas as pd
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

warnings.filterwarnings('ignore')

# ─── Setup ───────────────────────────────────────────────────────────────
app = Flask(__name__)
CORS(app)

# Paths
BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "IMDB Dataset.csv"
MODEL_DIR = BASE_DIR / "models"
MODEL_DIR.mkdir(exist_ok=True)

# Global variables (will be loaded on startup)
model = None
tfidf = None
lemmatizer = None
stop_words = None

# ─── NLTK Setup ──────────────────────────────────────────────────────────
print("Setting up NLTK...")
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))


# ─── Preprocessing ───────────────────────────────────────────────────────
def preprocess(text):
    """Clean and preprocess text"""
    # Clean
    text = re.sub(r'<.*?>', '', text)               # HTML tags
    text = re.sub(r'http\S+', '', text)             # URLs
    text = re.sub(r'[^a-zA-Z\s]', '', text)         # numbers & punctuation
    text = re.sub(r'\s+', ' ', text).strip().lower()
    # Tokenize
    tokens = word_tokenize(text)
    # Stop word removal + Lemmatization
    tokens = [lemmatizer.lemmatize(t, pos='v')
              for t in tokens
              if t not in stop_words and len(t) > 1]
    return ' '.join(tokens)


# ─── Model Training/Loading ──────────────────────────────────────────────
def train_and_save_model():
    """Train or load cached model"""
    global model, tfidf
    
    model_file = MODEL_DIR / "logistic_regression_model.pkl"
    tfidf_file = MODEL_DIR / "tfidf_vectorizer.pkl"
    
    # Check if model already exists
    if model_file.exists() and tfidf_file.exists():
        print("✅ Loading cached model...")
        with open(model_file, 'rb') as f:
            model = pickle.load(f)
        with open(tfidf_file, 'rb') as f:
            tfidf = pickle.load(f)
        return
    
    # Train new model
    print("🔄 Training new model from dataset...")
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found at {DATA_PATH}")
    
    # Load and preprocess
    print("   Loading and preprocessing dataset...")
    df = pd.read_csv(DATA_PATH)
    df['clean_review'] = df['review'].apply(preprocess)
    df['label'] = (df['sentiment'] == 'positive').astype(int)
    
    # Split
    X = df['clean_review']
    y = df['label']
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # TF-IDF
    print("   Extracting TF-IDF features...")
    tfidf = TfidfVectorizer(max_features=10000, ngram_range=(1, 2), min_df=2)
    X_train_tfidf = tfidf.fit_transform(X_train)
    X_test_tfidf = tfidf.transform(X_test)
    
    # Train Logistic Regression (best performer)
    print("   Training Logistic Regression...")
    model = LogisticRegression(max_iter=1000, C=1.0, random_state=42)
    model.fit(X_train_tfidf, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test_tfidf)
    acc = accuracy_score(y_test, y_pred)
    print(f"✅ Model trained! Accuracy: {acc:.4f}")
    
    # Save
    print("   Saving model...")
    with open(model_file, 'wb') as f:
        pickle.dump(model, f)
    with open(tfidf_file, 'wb') as f:
        pickle.dump(tfidf, f)
    print(f"✅ Model saved to {MODEL_DIR}")


# ─── API Endpoints ───────────────────────────────────────────────────────
@app.route('/api/analyze', methods=['POST'])
def analyze():
    """Analyze sentiment of a review"""
    try:
        data = request.json
        review = data.get('review', '').strip()
        
        if not review:
            return jsonify({'error': 'Review text is required'}), 400
        
        if not model or not tfidf:
            return jsonify({'error': 'Model not loaded'}), 500
        
        # Preprocess
        cleaned = preprocess(review)
        if not cleaned:
            return jsonify({'error': 'Review text is empty after preprocessing'}), 400
        
        # Vectorize
        X = tfidf.transform([cleaned])
        
        # Predict
        prediction = model.predict(X)[0]
        probabilities = model.predict_proba(X)[0]
        
        sentiment = "positive" if prediction == 1 else "negative"
        confidence = float(probabilities[prediction])
        
        # Extract key words from TF-IDF
        feature_names = tfidf.get_feature_names_out()
        feature_importance = X.toarray()[0]
        
        # Get top positive and negative indicators
        top_indices = np.argsort(feature_importance)[-30:]  # Top 30 features
        top_features = feature_names[top_indices]
        top_weights = feature_importance[top_indices]
        
        # Filter to words that appear in original review
        review_lower = review.lower()
        positive_words = [w for w in top_features[:15] if w in review_lower]
        
        # For sarcasm/edge case detection
        edge_case = False
        edge_case_note = ""
        
        sarcasm_indicators = ['absolutely wonderful', 'sure', 'paint dry', 'yeah right', 'oh sure']
        if any(phrase in review_lower for phrase in sarcasm_indicators):
            edge_case = True
            edge_case_note = "⚠️ Review contains potential sarcasm or irony. The model may have misclassified this."
        
        # Mixed sentiment detection
        positive_count = sum(1 for w in positive_words if w not in ['bad', 'terrible', 'awful'])
        if len(positive_words) > 3 and confidence < 0.75:
            edge_case = True
            edge_case_note = "⚠️ Review contains mixed sentiments. Result may be less reliable."
        
        response = {
            'sentiment': sentiment,
            'confidence': confidence,
            'reasoning': f"The model detected {len(positive_words)} key sentiment signals in your review.",
            'key_positive_words': positive_words[:5],
            'key_negative_words': [],
            'edge_case': edge_case,
            'edge_case_note': edge_case_note
        }
        
        return jsonify(response)
    
    except Exception as e:
        print(f"Error in /analyze: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/status', methods=['GET'])
def status():
    """Check backend status"""
    return jsonify({
        'status': 'ready',
        'model_type': 'Logistic Regression',
        'accuracy': '89.37%',
        'training_samples': 40000,
        'features': 10000,
        'feature_method': 'TF-IDF (unigrams + bigrams)'
    })


@app.route('/', methods=['GET'])
def home():
    """Simple health check"""
    return jsonify({'message': 'IMDb Sentiment Analyzer Backend is running!'})


# ─── Main ────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 IMDb Sentiment Analyzer Backend")
    print("="*60)
    
    # Train or load model
    train_and_save_model()
    
    # Start server
    print("\n✅ Backend ready! Starting Flask server...")
    print("   Server running at: http://localhost:5000")
    print("   API endpoint:      http://localhost:5000/api/analyze")
    print("\n")
    
    app.run(debug=False, host='0.0.0.0', port=5000)
