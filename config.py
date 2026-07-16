"""
Configuration file for Phishing Detection System
"""

# Model Configuration
MODEL_CONFIG = {
    'random_forest': {
        'n_estimators': 100,
        'max_depth': 15,
        'random_state': 42,
        'n_jobs': -1
    },
    'logistic_regression': {
        'max_iter': 1000,
        'random_state': 42,
        'n_jobs': -1
    },
    'decision_tree': {
        'max_depth': 15,
        'random_state': 42
    }
}

# Data Configuration
DATA_CONFIG = {
    'test_size': 0.2,
    'random_state': 42,
    'n_samples_training': 2000,
    'shuffle': True
}

# Feature Configuration
FEATURE_CONFIG = {
    'use_whois': False,  # Set to True to enable WHOIS domain age lookup (slower)
    'normalize_features': True,
    'handle_missing_values': True
}

# Flask Configuration
FLASK_CONFIG = {
    'debug': True,
    'host': '0.0.0.0',
    'port': 5000,
    'max_content_length': 16 * 1024 * 1024  # 16MB max request size
}

# Database Configuration
DB_CONFIG = {
    'path': 'data/scan_history.db',
    'history_limit': 50,
    'auto_cleanup': True,
    'cleanup_days': 30  # Keep last 30 days of data
}

# Suspicious Keywords
SUSPICIOUS_KEYWORDS = [
    'login', 'signin', 'verify', 'account', 'confirm', 'update',
    'secure', 'bank', 'paypal', 'amazon', 'apple', 'microsoft',
    'reset', 'suspended', 'unlock', 'validate', 'authenticate',
    'password', 'urgent', 'action', 'required', 'confirm-identity',
    'verify-account', 'click-here', 'update-billing', 'renew'
]

# Prediction Thresholds
PREDICTION_THRESHOLDS = {
    'high_confidence': 0.8,
    'medium_confidence': 0.6,
    'low_confidence': 0.4
}

# Risk Levels
RISK_LEVELS = {
    'LOW': 'Legitimate website - Safe to visit',
    'MEDIUM': 'Suspicious indicators - Proceed with caution',
    'HIGH': 'Phishing detected - Do not proceed'
}

# File Paths
FILE_PATHS = {
    'model': 'models/random_forest_model.pkl',
    'scaler': 'models/scaler.pkl',
    'report': 'reports/model_evaluation_report.json',
    'feature_importance': 'reports/feature_importance.png',
    'confusion_matrices': 'reports/confusion_matrices.png',
    'roc_curves': 'reports/roc_curves.png'
}

# Logging Configuration
LOGGING_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': 'logs/phishing_detector.log'
}
