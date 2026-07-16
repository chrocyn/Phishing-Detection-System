"""
Main training script for Phishing Detection System
Orchestrates data preprocessing, model training, and evaluation
"""

import sys
import os
from src.utils.data_preprocessor import DataPreprocessor
from src.ml_models.model_trainer import ModelTrainer


def main():
    """Main training pipeline"""
    
    print("\n" + "=" * 80)
    print("AI-BASED PHISHING DETECTION SYSTEM - TRAINING PIPELINE")
    print("=" * 80 + "\n")
    
    # Step 1: Create or load dataset
    print("STEP 1: Preparing Dataset")
    print("-" * 80)
    
    preprocessor = DataPreprocessor(use_whois=False)  # Set to True to use WHOIS (slower)
    
    # Create sample dataset (in production, load real dataset from CSV)
    print("Creating sample dataset...")
    df = preprocessor.create_sample_dataset(n_samples=2000)
    print(f"Dataset created: {len(df)} samples")
    print(f"Legitimate URLs: {(df['label'] == 0).sum()}")
    print(f"Phishing URLs: {(df['label'] == 1).sum()}\n")
    
    # Step 2: Preprocess data
    print("STEP 2: Feature Extraction and Preprocessing")
    print("-" * 80)
    
    X_train, X_test, y_train, y_test, feature_names = preprocessor.preprocess(df)
    
    # Save the scaler for later use
    preprocessor.save_scaler('models/scaler.pkl')
    print("Scaler saved for inference.\n")
    
    # Step 3: Train models
    print("STEP 3: Model Training")
    print("-" * 80 + "\n")
    
    trainer = ModelTrainer()
    trainer.train_models(X_train, y_train, feature_names)
    
    # Step 4: Evaluate models
    print("STEP 4: Model Evaluation")
    print("-" * 80)
    
    results = trainer.evaluate_models(X_test, y_test)
    
    # Step 5: Generate visualizations
    print("\nSTEP 5: Generating Visualizations")
    print("-" * 80)
    
    trainer.plot_feature_importance(model_name='Random Forest', top_n=12)
    trainer.plot_confusion_matrices()
    trainer.plot_roc_curves(y_test)
    print()
    
    # Step 6: Save best model
    print("STEP 6: Saving Best Model")
    print("-" * 80)
    
    best_model_path = f'models/{trainer.best_model_name.replace(" ", "_").lower()}_model.pkl'
    trainer.save_model(trainer.best_model_name, best_model_path)
    print()
    
    # Step 7: Generate report
    print("STEP 7: Generating Report")
    print("-" * 80)
    
    report = trainer.generate_report()
    print()
    
    print("=" * 80)
    print("TRAINING PIPELINE COMPLETED SUCCESSFULLY!")
    print(f"Best Model: {trainer.best_model_name}")
    print(f"F1-Score: {results[trainer.best_model_name]['f1_score']:.4f}")
    print("=" * 80 + "\n")
    
    return trainer, preprocessor


if __name__ == "__main__":
    trainer, preprocessor = main()
