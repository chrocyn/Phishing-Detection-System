"""
Verification and Testing Script
Tests all components of the Phishing Detection System
"""

import os
import sys
from pathlib import Path

# Add parent directory to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))


def verify_directory_structure():
    """Verify all required directories exist"""
    print("\n[TEST 1] Verifying Directory Structure")
    print("-" * 60)
    
    required_dirs = [
        'src',
        'src/utils',
        'src/ml_models',
        'src/backend',
        'src/frontend',
        'src/frontend/static',
        'data',
        'models',
        'reports'
    ]
    
    all_exist = True
    for dir_name in required_dirs:
        dir_path = project_root / dir_name
        exists = dir_path.exists()
        status = "✓" if exists else "✗"
        print(f"{status} {dir_name}/")
        if not exists:
            all_exist = False
    
    return all_exist


def verify_file_structure():
    """Verify all required files exist"""
    print("\n[TEST 2] Verifying File Structure")
    print("-" * 60)
    
    required_files = [
        'train_model.py',
        'quickstart.py',
        'config.py',
        'requirements.txt',
        'README.md',
        'src/__init__.py',
        'src/utils/__init__.py',
        'src/utils/feature_extractor.py',
        'src/utils/data_preprocessor.py',
        'src/utils/advanced_features.py',
        'src/ml_models/__init__.py',
        'src/ml_models/model_trainer.py',
        'src/backend/__init__.py',
        'src/backend/app.py',
        'src/frontend/index.html',
        'src/frontend/static/style.css',
        'src/frontend/static/script.js'
    ]
    
    all_exist = True
    for file_name in required_files:
        file_path = project_root / file_name
        exists = file_path.exists()
        status = "✓" if exists else "✗"
        print(f"{status} {file_name}")
        if not exists:
            all_exist = False
    
    return all_exist


def verify_imports():
    """Verify all modules can be imported"""
    print("\n[TEST 3] Verifying Module Imports")
    print("-" * 60)
    
    modules_to_test = [
        ('src.utils.feature_extractor', 'FeatureExtractor'),
        ('src.utils.data_preprocessor', 'DataPreprocessor'),
        ('src.ml_models.model_trainer', 'ModelTrainer'),
        ('src.utils.advanced_features', 'URLAnalyzer'),
    ]
    
    all_imports_ok = True
    for module_name, class_name in modules_to_test:
        try:
            module = __import__(module_name, fromlist=[class_name])
            cls = getattr(module, class_name)
            print(f"✓ {module_name}.{class_name}")
        except Exception as e:
            print(f"✗ {module_name}.{class_name}: {str(e)}")
            all_imports_ok = False
    
    return all_imports_ok


def test_feature_extraction():
    """Test feature extraction functionality"""
    print("\n[TEST 4] Testing Feature Extraction")
    print("-" * 60)
    
    try:
        from src.utils.feature_extractor import FeatureExtractor
        
        # Test URLs
        test_urls = [
            "https://www.google.com",
            "http://fake-verify-account.xyz/login",
            "https://amazon.com/products"
        ]
        
        for url in test_urls:
            features = FeatureExtractor.extract_all_features(url)
            feature_count = len(features)
            print(f"✓ {url}")
            print(f"  -> Extracted {feature_count} features")
        
        # Verify all expected features present
        feature_names = FeatureExtractor.get_feature_names()
        print(f"\n✓ All {len(feature_names)} expected features available")
        
        return True
    
    except Exception as e:
        print(f"✗ Feature extraction failed: {str(e)}")
        return False


def test_data_preprocessing():
    """Test data preprocessing functionality"""
    print("\n[TEST 5] Testing Data Preprocessing")
    print("-" * 60)
    
    try:
        from src.utils.data_preprocessor import DataPreprocessor
        
        # Create sample dataset
        preprocessor = DataPreprocessor(use_whois=False)
        print("Creating sample dataset...")
        df = preprocessor.create_sample_dataset(n_samples=100)
        print(f"✓ Created dataset with {len(df)} samples")
        print(f"  -> Legitimate: {(df['label'] == 0).sum()}")
        print(f"  -> Phishing: {(df['label'] == 1).sum()}")
        
        # Test feature extraction
        print("\nExtracting features...")
        X = preprocessor.extract_features_from_dataset(df, use_whois=False)
        print(f"✓ Extracted features: {X.shape}")
        
        return True
    
    except Exception as e:
        print(f"✗ Data preprocessing failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_model_creation():
    """Test model trainer"""
    print("\n[TEST 6] Testing Model Trainer")
    print("-" * 60)
    
    try:
        from src.ml_models.model_trainer import ModelTrainer
        
        # Create trainer
        trainer = ModelTrainer()
        print("✓ ModelTrainer initialized")
        
        # Verify model dictionary
        print(f"✓ {len(trainer.models)} models available for training")
        
        return True
    
    except Exception as e:
        print(f"✗ Model trainer initialization failed: {str(e)}")
        return False


def test_advanced_features():
    """Test advanced features module"""
    print("\n[TEST 7] Testing Advanced Features")
    print("-" * 60)
    
    try:
        from src.utils.advanced_features import (
            BlacklistChecker, DomainReputation, URLAnalyzer
        )
        
        print("✓ BlacklistChecker imported")
        print("✓ DomainReputation imported")
        print("✓ URLAnalyzer imported")
        
        # Test URL analyzer
        analyzer = URLAnalyzer()
        test_url = "https://www.example.com"
        analysis = analyzer.analyze_comprehensive(test_url)
        print(f"\n✓ URL analysis completed")
        print(f"  -> Domain: {analysis['domain']}")
        print(f"  -> Protocol: {analysis['protocol']}")
        
        return True
    
    except Exception as e:
        print(f"✗ Advanced features test failed: {str(e)}")
        return False


def check_dependencies():
    """Check if all required dependencies are installed"""
    print("\n[TEST 8] Checking Dependencies")
    print("-" * 60)
    
    required_packages = {
        'flask': 'Flask',
        'pandas': 'pandas',
        'numpy': 'numpy',
        'sklearn': 'scikit-learn',
        'flask_cors': 'Flask-CORS',
        'matplotlib': 'matplotlib',
        'seaborn': 'seaborn'
    }
    
    all_installed = True
    for import_name, package_name in required_packages.items():
        try:
            __import__(import_name)
            print(f"✓ {package_name}")
        except ImportError:
            print(f"✗ {package_name} - NOT INSTALLED")
            all_installed = False
    
    return all_installed


def run_all_tests():
    """Run all verification tests"""
    print("\n" + "=" * 60)
    print("PHISHING DETECTION SYSTEM - VERIFICATION TESTS")
    print("=" * 60)
    
    tests = [
        ("Directory Structure", verify_directory_structure),
        ("File Structure", verify_file_structure),
        ("Module Imports", verify_imports),
        ("Feature Extraction", test_feature_extraction),
        ("Data Preprocessing", test_data_preprocessing),
        ("Model Creation", test_model_creation),
        ("Advanced Features", test_advanced_features),
        ("Dependencies", check_dependencies),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"✗ {test_name} - Unexpected error: {str(e)}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"{status:10} - {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! System is ready to use.")
        print("\nNext steps:")
        print("1. Run: python train_model.py")
        print("2. Run: python quickstart.py")
        print("3. Access: http://localhost:5000")
        return True
    else:
        print("\n⚠ Some tests failed. Please fix the issues above.")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
