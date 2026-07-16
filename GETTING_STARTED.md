# Getting Started Guide - Phishing Detection System

## ⚡ Quick Start (5 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Train the Model
```bash
python train_model.py
```
This will:
- Create sample dataset (2000 URLs)
- Train 3 ML models
- Select best model (Random Forest)
- Save trained model and scaler

### Step 3: Start the Server
```bash
python quickstart.py
```

### Step 4: Open in Browser
Navigate to: **http://localhost:5000**

---

## 📋 Detailed Step-by-Step Instructions

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- 500MB free disk space
- Modern web browser

### Installation

#### 1. Navigate to Project Directory
```bash
cd "c:\Users\Ashwin Ezra\OneDrive\Desktop\Harshitha Project"
```

#### 2. Create Virtual Environment (Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

Output should show:
```
Successfully installed flask-2.3.2, pandas-2.0.3, scikit-learn-1.3.0, ...
```

#### 4. Verify Installation
```bash
python verify.py
```

Expected output:
```
[TEST 1] Verifying Directory Structure
✓ src/
✓ src/utils/
✓ src/ml_models/
...
[TEST 8] Checking Dependencies
✓ Flask
✓ pandas
✓ numpy
✓ scikit-learn
✓ Flask-CORS
✓ matplotlib
✓ seaborn

Total: 8/8 tests passed

🎉 All tests passed! System is ready to use.
```

---

## 🤖 Model Training

### Train the Model (First Time Required)
```bash
python train_model.py
```

#### What Happens During Training:
1. **Dataset Creation**
   - 2000 URLs (50% phishing, 50% legitimate)
   - Sample URLs generated with realistic patterns

2. **Feature Extraction**
   - Analyzes each URL
   - Extracts 16 features
   - Progress shown every 100 URLs

3. **Model Training**
   - Random Forest: 100 decision trees
   - Logistic Regression: Linear classifier
   - Decision Tree: Single tree classifier
   - Takes ~5-10 seconds

4. **Model Evaluation**
   - Tests on 20% of data
   - Calculates accuracy, precision, recall, F1
   - Selects best model (Random Forest)

5. **Report Generation**
   - `reports/model_evaluation_report.json` - Metrics
   - `reports/feature_importance.png` - Feature chart
   - `reports/confusion_matrices.png` - Confusion matrix
   - `reports/roc_curves.png` - ROC curves

### Example Output:
```
================================================================================
AI-BASED PHISHING DETECTION SYSTEM - TRAINING PIPELINE
================================================================================

STEP 1: Preparing Dataset
Dataset created: 2000 samples
Legitimate URLs: 1000
Phishing URLs: 1000

STEP 2: Feature Extraction and Preprocessing
Creating sample dataset...
Extracting features from URLs...
Processed 100/2000 URLs
Processed 200/2000 URLs
...

STEP 3: Model Training
Training Random Forest...
✓ Random Forest trained

Training Logistic Regression...
✓ Logistic Regression trained

Training Decision Tree...
✓ Decision Tree trained

STEP 4: Model Evaluation
================================================================================

Random Forest:
----------------------------------------
Accuracy:  0.9523
Precision: 0.9486
Recall:    0.9545
F1-Score:  0.9515
Confusion Matrix:
[[185  10]
 [ 11 194]]

================================================================================
✓ Best Model: Random Forest
  F1-Score: 0.9515
```

---

## 🚀 Running the Application

### Option 1: Using Quickstart Menu (Recommended)
```bash
python quickstart.py
```

Interactive menu:
```
================================================================================
PHISHING DETECTION SYSTEM - MAIN MENU
================================================================================

Options:
  1. Start Web Application (http://localhost:5000)
  2. Train/Update Machine Learning Model
  3. View Documentation (README.md)
  4. Exit

Select option (1-4): 1
```

### Option 2: Direct Flask Launch
```bash
python -m src.backend.app
```

### Option 3: Using Batch Script (Windows)
Create `run.bat`:
```batch
@echo off
python -m src.backend.app
```
Then double-click `run.bat`

---

## 💻 Using the Web Interface

### 1. Access the Application
Open browser: **http://localhost:5000**

### 2. Predict URL
1. Enter a URL in the input field
2. Examples:
   - `https://www.google.com` (Legitimate)
   - `https://verify-account-secure.xyz/login` (Phishing)
   - `https://amazon.com` (Legitimate)
   - `http://paypal-confirm-verify.tk/signin` (Phishing)
3. Click "Check URL" button
4. View results:
   - **Prediction**: Legitimate or Phishing
   - **Confidence**: 0-100% probability
   - **Risk Level**: Low, Medium, or High  
   - **Explanation**: Key factors influencing prediction

### 3. View Scan History
- Navigate to "History" section
- See all previously scanned URLs
- Shows prediction and confidence for each
- Click "Refresh History" to reload
- Click "Clear History" to reset (optional)

### 4. Check Statistics
- Navigate to "Statistics" section
- See total scans, phishing detected, legitimate verified
- View average confidence score
- Auto-refreshes every 30 seconds

### 5. Learn About Features
- Navigate to "About" section
- Understand how features are analyzed
- See which features are examined
- Learn about model performance

---

## 🔧 API Usage Examples

### Using cURL

#### Predict URL
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d "{\"url\": \"https://example.com\"}"
```

Response:
```json
{
  "url": "https://example.com",
  "prediction": "Legitimate",
  "confidence": 0.95,
  "risk_level": "Low",
  "features": {
    "url_length": 18,
    "domain_length": 11,
    ...
  },
  "explanation": [
    "✓ Uses HTTPS protocol (secure)",
    "✓ No suspicious keywords detected"
  ]
}
```

#### Get History
```bash
curl http://localhost:5000/api/history
```

#### Get Statistics
```bash
curl http://localhost:5000/api/statistics
```

### Using Python

```python
import requests
import json

BASE_URL = "http://localhost:5000"

# Predict URL
response = requests.post(
    f"{BASE_URL}/api/predict",
    json={"url": "https://example.com"}
)
result = response.json()
print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence'] * 100:.1f}%")

# Get statistics
response = requests.get(f"{BASE_URL}/api/statistics")
stats = response.json()
print(f"Total scans: {stats['total_scans']}")
```

### Using JavaScript

```javascript
async function checkURL(url) {
    const response = await fetch('/api/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ url })
    });
    const result = await response.json();
    return result;
}

checkURL('https://example.com').then(result => {
    console.log(`Prediction: ${result.prediction}`);
    console.log(`Confidence: ${result.confidence * 100}%`);
});
```

---

## 📊 Understanding Results

### Prediction Output

#### Legitimate Website
```
✓ LEGITIMATE (Green)

Confidence: 95%
Risk Level: Low

Explanation:
✓ Uses HTTPS protocol (secure)
✓ No suspicious keywords detected
✓ Normal URL structure
```

#### Phishing Website
```
🚨 PHISHING (Red)

Confidence: 92%
Risk Level: High

Explanation:
⚠ Contains 'verify' and 'login' keywords
⚠ Non-standard domain extension (.xyz)
⚠ Excessive subdomains
```

### Confidence Scoring
- **90-100%**: Very confident prediction
- **75-89%**: Confident prediction
- **60-74%**: Reasonable confidence
- Below 60%: Low confidence (verify manually)

---

## 🔒 Security Notes

### What This System Does
✓ Analyzes URL structure and attributes
✓ Detects common phishing patterns
✓ Provides quick assessment
✓ Assists human judgment

### What This System Does NOT Do
✗ Access website content
✗ Bypass CAPTCHA or authentication
✗ Override browser security
✗ Replace security best practices

### Safety Recommendations
1. Never enter passwords into suspicious sites
2. Always verify SSL certificates
3. Check sender email addresses carefully
4. Use official links from trusted sources
5. Enable 2-factor authentication
6. Keep browser and antivirus updated

---

## 🐛 Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'flask'"
**Solution:**
```bash
pip install flask
# Or install all requirements
pip install -r requirements.txt
```

### Problem: "Address already in use"
**Solution:** 
The port 5000 is in use by another application.

Option 1: Stop other application
```bash
# On Windows - find process using port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

Option 2: Change port in Flask app
Edit `src/backend/app.py`:
```python
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)  # Use 5001 instead
```

### Problem: "FileNotFoundError: models/random_forest_model.pkl"
**Solution:**
Model not trained yet. Run:
```bash
python train_model.py
```

### Problem: Slow feature extraction
**Solution:**
WHOIS lookup is slow. In `config.py`, set:
```python
FEATURE_CONFIG = {
    'use_whois': False  # Disable WHOIS
}
```

### Problem: Database error
**Solution:**
Reset database:
```bash
# Delete old database
del data/scan_history.db
# Restart app - it will create new database
```

### Problem: Low accuracy on custom URLs
**Solution:**
The model is trained on generated sample data. For better accuracy:
1. Train with real dataset from Kaggle
2. Collect more diverse phishing examples
3. Retrain the model with larger dataset

---

## 📈 Performance Tips

### For Development
```bash
# Enable debug mode
python -m src.backend.app --debug
```

### For Production
```bash
# Disable debug, use production server
python -m gunicorn src.backend.app:app --workers 4
```

### Improve Accuracy
1. Train with real dataset (1000+ URLs)
2. Add more features (SSL cert analysis, page content)
3. Use ensemble of models
4. Regularly update with new phishing samples

---

## 🎯 Next Steps

### After Successful Installation

1. **Explore the Code**
   - Read `ARCHITECTURE.md` for technical details
   - Review feature extraction logic
   - Understand ML pipeline

2. **Customize for Your Needs**
   - Modify suspicious keywords list
   - Adjust confidence thresholds
   - Train with your own dataset

3. **Integrate with Your System**
   - Use API endpoints in your application
   - Build plugins for browsers
   - Add to security dashboards

4. **Improve the Model**
   - Collect real phishing URLs
   - Retrain with larger dataset
   - Test with different ML algorithms

---

## 📞 Support & Resources

### Documentation Files
- **README.md** - Complete system documentation
- **ARCHITECTURE.md** - Technical architecture details
- **This file** - Getting started guide
- **config.py** - Configuration options

### Related Tools
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Python Official Docs](https://docs.python.org/3/)

### Phishing Resources
- [OWASP Phishing Prevention](https://owasp.org/)
- [Google Safe Browsing](https://safebrowsing.google.com/)
- [VirusTotal](https://www.virustotal.com/)

---

## ✅ Checklist for First Run

- [ ] Python 3.8+ installed
- [ ] Project downloaded/cloned
- [ ] Virtual environment created (recommended)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Verification passed (`python verify.py`)
- [ ] Model trained (`python train_model.py`)
- [ ] Server started (`python quickstart.py`)
- [ ] Browser opened to `http://localhost:5000`
- [ ] Test URL scanned successfully
- [ ] Statistics dashboard visible
- [ ] Scan history populated

---

**Ready to detect phishing? Let's go! 🚀**

For detailed technical information, see [ARCHITECTURE.md](ARCHITECTURE.md)

For complete documentation, see [README.md](README.md)
