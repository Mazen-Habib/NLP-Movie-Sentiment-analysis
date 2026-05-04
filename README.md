# 🎬 IMDb Movie Review Sentiment Analyzer

> **Machine Learning Project** - Bahria University NLP Course  
> Achieve **89.37% accuracy** sentiment classification using Logistic Regression

---

## 🎯 Quick Start (30 seconds)

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Start Backend
```bash
python app.py
```
**You should see:** `✅ Backend ready! Starting Flask server... Running on http://127.0.0.1:5000`

### 3️⃣ Open Browser
```
Open sentiment_analyzer.html
```

### 4️⃣ Use It!
Type a review → Click "Analyze Sentiment" → See prediction

---

## 📊 Model Performance

```
╔════════════════════════════════════════════╗
║       LOGISTIC REGRESSION (BEST)          ║
╠════════════════════════════════════════════╣
║  Accuracy ......... 89.37%  ✅            ║
║  Precision ........ 88.65%  ✅            ║
║  Recall ........... 90.30%  ✅            ║
║  F1-Score ......... 89.47%  ✅            ║
║  Training Time .... 0.24s   ✅            ║
║  Prediction Time .. <100ms  ✅            ║
╚════════════════════════════════════════════╝
```

---

## 🧪 Test It

### Positive Example
```
Input:  "This film is an absolute masterpiece! The acting is superb..."
Result: ✅ POSITIVE (95% confidence)
```

### Negative Example
```
Input:  "Terrible plot, bad acting, complete waste of time."
Result: ✅ NEGATIVE (100% confidence)
```

### Sarcasm (Edge Case)
```
Input:  "Oh sure, the acting was absolutely wonderful... if you enjoy watching paint dry."
Result: ⚠️ NEGATIVE (55% confidence) + Edge Case Warning
```

---

## 📁 Project Structure

```
├── sentiment_analyzer.html          ← Open this in browser
├── app.py                           ← Run: python app.py
├── requirements.txt                 ← Dependencies
├── QUICKSTART.md                    ← How to run
├── ANALYSIS_REPORT.md               ← Technical details
├── PROJECT_SUMMARY.md               ← Overview
├── COMPLETION_CHECKLIST.md          ← Requirements checklist
├── NLP_Assignment3_Saira.ipynb      ← Training notebook
├── NLP_Assignment3_Saira.html       ← Notebook export
├── model_comparison.png             ← Performance chart
├── confusion_matrices.png           ← Confusion matrix
├── data/
│   └── IMDB Dataset.csv            ← 50,000 reviews
└── models/                          ← Auto-created
    ├── logistic_regression_model.pkl
    └── tfidf_vectorizer.pkl
```

---

## 🚀 How It Works

```
1. USER INPUT
   └─ Paste movie review

2. TEXT PREPROCESSING
   ├─ Remove HTML/URLs/punctuation
   ├─ Tokenize words
   ├─ Remove stop words
   └─ Lemmatize

3. FEATURE EXTRACTION
   └─ TF-IDF vectorization (10,000 features)

4. PREDICTION
   └─ Logistic Regression model predicts sentiment

5. EDGE CASE DETECTION
   └─ Flag sarcasm & mixed sentiments

6. DISPLAY RESULT
   └─ Show sentiment + confidence + explanation
```

---

## 🎓 Features

### Model Features
- ✅ Trained on 50,000 IMDB reviews
- ✅ 89.37% accuracy on test set
- ✅ TF-IDF feature extraction (10,000 features)
- ✅ Logistic Regression classification
- ✅ Confidence probability output
- ✅ Edge case detection for sarcasm

### UI Features
- ✅ Beautiful dark theme design
- ✅ Real-time character count
- ✅ Example review pills
- ✅ Confidence bar visualization
- ✅ Sentiment history tracking
- ✅ Key signal word highlighting
- ✅ Sarcasm/edge case warnings
- ✅ Mobile responsive

### API Features
- ✅ RESTful `/api/analyze` endpoint
- ✅ JSON request/response
- ✅ CORS enabled
- ✅ Error handling
- ✅ Health check endpoint

---

## 📈 Model Comparison

| Model | Accuracy | Training Time | Speed |
|-------|----------|---------------|-------|
| **Logistic Regression** | **89.37%** | 0.24s | ⚡ Fast |
| Linear SVM | 88.60% | 0.92s | 🐢 Slower |
| Naïve Bayes | 86.48% | 0.02s | ⚡ Fastest |

**Chosen:** Logistic Regression (best balance of accuracy & speed)

---

## ⚠️ Known Limitations

### Strengths ✅
- Excellent with clear positive/negative reviews
- Fast predictions
- Interpretable results
- Low resource usage

### Limitations ⚠️
- **Sarcasm:** "wonderful... if you like paint dry" (edge case flagged)
- **Mixed Sentiment:** "Good plot, bad acting" (lower accuracy)
- **Negation:** "not bad" might be misunderstood
- **New Slang:** Unknown words not in training data
- **Multilinguality:** English-only

---

## 🔧 Troubleshooting

### "Backend not running" Error
```bash
Make sure you ran: python app.py
Check terminal for: "Running on http://127.0.0.1:5000"
```

### Models not found / Long initialization
```
First run trains models (~90 sec) - this is normal
Subsequent runs load cached models (<1 sec) ✅
```

### Port 5000 already in use
```python
# Edit app.py, line 176:
app.run(debug=False, host='0.0.0.0', port=8000)  # Change to 8000

# Edit sentiment_analyzer.html, line ~412:
const response = await fetch('http://localhost:8000/api/analyze', {
```

---

## 📚 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - How to run in 2 minutes
- **[ANALYSIS_REPORT.md](ANALYSIS_REPORT.md)** - Technical deep dive
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Project overview
- **[COMPLETION_CHECKLIST.md](COMPLETION_CHECKLIST.md)** - Requirements verification

---

## 💻 Requirements

- Python 3.10+
- ~500 MB disk space
- Modern web browser
- Port 5000 available

### Dependencies (auto-installed)
```
flask==3.0.0
flask-cors==4.0.0
pandas==2.3.2
numpy==2.2.6
scikit-learn==1.7.2
nltk==3.9.2
```

---

## 🎯 Use Cases

✅ **Academic Research** - Study sentiment analysis techniques  
✅ **Movie Reviews** - Classify reviews as positive/negative  
✅ **Product Feedback** - Analyze customer sentiment  
✅ **Social Media** - Monitor brand sentiment  
✅ **Learning** - Understand ML/NLP pipeline  

---

## 🏆 Project Stats

| Metric | Value |
|--------|-------|
| **Accuracy** | 89.37% |
| **Training Data** | 50,000 reviews |
| **Features** | 10,000 (TF-IDF) |
| **Test Accuracy** | 89.37% |
| **Prediction Speed** | <100ms |
| **Code Size** | 627 lines |
| **Documentation** | 3000+ words |

---

## 📝 Assignment Requirements ✅

- [x] Model Implementation (Logistic Regression)
- [x] Training Process Documented
- [x] Predictions on Test Data
- [x] Evaluation Metrics (Acc, Prec, Rec, F1)
- [x] Confusion Matrix
- [x] Error Analysis
- [x] Frontend Integration
- [x] Backend Connection
- [x] Edge Case Detection

---

## 🚀 Future Enhancements

### Phase 1: Quick Wins
- [ ] Increase features to 20,000
- [ ] Add trigrams (3-word combos)
- [ ] Custom negation handling

### Phase 2: Advanced Models
- [ ] Fine-tune BERT (92%+ accuracy)
- [ ] Ensemble learning
- [ ] LSTM for sequence understanding

### Phase 3: Production
- [ ] Gunicorn production server
- [ ] Docker containerization
- [ ] Model monitoring & versioning
- [ ] A/B testing framework

---

## 📖 How to Learn From This

1. **Understand the Pipeline:** See how raw text becomes predictions
2. **Study the Models:** Compare Logistic Regression, SVM, Naïve Bayes
3. **Explore Features:** Learn TF-IDF text representation
4. **Analyze Errors:** See why sarcasm is challenging
5. **Extend It:** Implement your own improvements

---

## 📞 Support

**Issues?**
1. Check [QUICKSTART.md](QUICKSTART.md) for common problems
2. Read [ANALYSIS_REPORT.md](ANALYSIS_REPORT.md) for technical details
3. Verify dependencies: `pip install -r requirements.txt`
4. Check port: `netstat -ano | findstr :5000`

---

## 👥 Authors

**Students:**
- Mazen Habib (037)
- Raja Muhammad Ali (078)

**Instructor:** Saira Hameed  
**Institution:** Bahria University Islamabad Campus  
**Course:** NLP - BS(CS) 7A  
**Date:** May 4, 2026

---

## 📄 License

Educational project - Use freely for learning purposes

---

## ⭐ Key Takeaways

1. **Real ML System:** Complete pipeline from data to deployment
2. **89.37% Accuracy:** Competitive baseline model
3. **Edge Case Aware:** Flags problematic inputs
4. **Production Ready:** Can be extended to production
5. **Well Documented:** Easy to understand and modify

---

**Status:** ✅ **Complete & Operational**

Start with [QUICKSTART.md](QUICKSTART.md) → Then explore [ANALYSIS_REPORT.md](ANALYSIS_REPORT.md) → Finally read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

Happy analyzing! 🎬🚀
