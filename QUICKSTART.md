# 🚀 Quick Start Guide - IMDb Sentiment Analyzer

## What is This?
A web-based sentiment analyzer that predicts whether movie reviews are positive or negative using a **machine learning model** trained on 50,000 IMDb reviews.

---

## ⚡ Quick Start (2 minutes)

### Step 1: Open Terminal
Open PowerShell or Command Prompt

### Step 2: Navigate to Project
```powershell
cd "c:\Users\Mazen\OneDrive\Bahria\sem 7\NLP\Project\NLP assign 3"
```

### Step 3: Start Backend
```powershell
python app.py
```

**You should see:**
```
============================================================
🚀 IMDb Sentiment Analyzer Backend
============================================================
✅ Backend ready! Starting Flask server...
   Server running at: http://localhost:5000
```

### Step 4: Open Browser
- Click: `sentiment_analyzer.html` in the project folder OR
- Type in browser: `file:///c:/Users/Mazen/OneDrive/Bahria/sem%207/NLP/Project/NLP%20assign%203/sentiment_analyzer.html`

### Step 5: Use It!
1. Type a movie review in the textarea
2. Click "Analyze Sentiment"
3. See the prediction with confidence %

---

## 📊 Model Performance

| Metric | Value |
|--------|-------|
| Accuracy | **89.37%** |
| Training Data | 50,000 reviews |
| Algorithm | Logistic Regression |
| Feature Method | TF-IDF |
| Processing Time | <100ms per review |

---

## 🧪 Try These Examples

### ✅ Positive Example
```
This film is an absolute masterpiece! The acting is superb, 
the cinematography is breathtaking, and the story kept me 
completely hooked from start to finish.
```
**Expected:** POSITIVE with ~95% confidence

### ✅ Negative Example
```
Terrible plot, bad acting, complete waste of time. I fell asleep 
halfway through and didn't even care about the ending.
```
**Expected:** NEGATIVE with ~100% confidence

### ⚠️ Sarcastic Example
```
Oh sure, the acting was absolutely wonderful... if you enjoy 
watching paint dry.
```
**Expected:** NEGATIVE with ~55% confidence + EDGE CASE WARNING

---

## 🛑 Troubleshooting

### Problem: "Backend not running" Error
**Solution:** Make sure you ran `python app.py` in terminal and it shows "Running on..."

### Problem: Models not found / Training takes long
**Solution:** This is normal! First run trains the model (~90 seconds). Subsequent runs load the cached model instantly.

### Problem: Port 5000 already in use
**Solution:** Edit `app.py` line 176:
```python
app.run(debug=False, host='0.0.0.0', port=5000)  # Change 5000 to 8000
```
Then update HTML line ~412:
```javascript
const response = await fetch('http://localhost:8000/api/analyze', {
```

---

## 📁 File Structure

```
NLP assign 3/
├── sentiment_analyzer.html     ← Frontend (open this in browser)
├── app.py                       ← Backend (run: python app.py)
├── requirements.txt             ← Dependencies
├── ANALYSIS_REPORT.md           ← Full technical report
├── NLP_Assignment3_Saira.ipynb  ← Training notebook
├── data/
│   └── IMDB Dataset.csv
└── models/                      ← Auto-created, stores trained models
    ├── logistic_regression_model.pkl
    └── tfidf_vectorizer.pkl
```

---

## 🔗 How It Works

```
You enter a review
         ↓
HTML sends to Flask backend (localhost:5000)
         ↓
Backend preprocesses text:
  - Remove HTML/URLs
  - Convert to lowercase
  - Remove punctuation
  - Tokenize words
  - Remove stop words
  - Lemmatize (word→base form)
         ↓
Convert to TF-IDF vector (10,000 features)
         ↓
Logistic Regression predicts:
  Positive? (probability 0-1)
  Negative? (probability 0-1)
         ↓
Return prediction + confidence
         ↓
Display result in browser
```

---

## 💡 Tips

1. **Longer reviews are better** - More text = better feature extraction
2. **Clear sentiment works best** - Straightforward positive/negative reviews
3. **Watch for edge cases** - Sarcasm and mixed sentiment may confuse the model
4. **History is saved** - Click any past result to analyze it again
5. **Use examples** - Click the colored pills to quickly test examples

---

## 🎯 Performance Notes

- **First start:** ~90 seconds (trains model once)
- **After training:** <1 second per prediction (loads cached model)
- **Per-review analysis:** <100ms
- **Backend:** Flask (development server)

---

## 🔧 Technical Stack

- **Frontend:** HTML5 + Vanilla JavaScript + CSS3
- **Backend:** Python Flask + CORS
- **ML:** Scikit-learn (Logistic Regression)
- **NLP:** NLTK (tokenization, lemmatization)
- **Data:** Pandas, NumPy
- **Models:** Persisted with Pickle

---

## ❓ Common Questions

**Q: Can I use this offline?**  
A: No, the backend needs to run. Both frontend and backend run locally on your machine.

**Q: How accurate is it?**  
A: 89.37% accuracy on test data. Works great for clear positive/negative reviews, struggles with sarcasm.

**Q: Can I train on my own data?**  
A: Yes, modify `app.py` line 84 to point to your CSV file with columns: `review`, `sentiment`

**Q: Why is sarcasm detected as an edge case?**  
A: Bag-of-words models see individual words ("wonderful") but miss context ("paint dry" = negative context).

**Q: Can I deploy this online?**  
A: Yes, but replace Flask with a production server (Gunicorn) and add authentication/rate limiting.

---

## 📞 Support

For issues:
1. Check terminal output for error messages
2. Read ANALYSIS_REPORT.md for technical details
3. Verify all dependencies are installed: `pip install -r requirements.txt`
4. Ensure port 5000 is free: `netstat -ano | findstr :5000`

---

**Status:** ✅ Ready to Use  
**Last Updated:** May 4, 2026
