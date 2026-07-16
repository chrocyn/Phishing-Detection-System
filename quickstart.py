"""
Quick Start Script for Phishing Detection System
Handles environment setup, model training, and server startup
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

class PhishingDetectorSetup:
    """Setup and launcher for Phishing Detection System"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.os_type = platform.system()
        
    def print_header(self, text):
        """Print formatted header"""
        print("\n" + "=" * 80)
        print(f"  {text}")
        print("=" * 80 + "\n")
    
    def print_step(self, step, text):
        """Print formatted step"""
        print(f"\n[STEP {step}] {text}")
        print("-" * 60)
    
    def check_python_version(self):
        """Check if Python version is compatible"""
        self.print_step(1, "Checking Python Version")
        
        version = sys.version_info
        print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
        
        if version.major < 3 or (version.major == 3 and version.minor < 8):
            print("❌ Error: Python 3.8+ required")
            sys.exit(1)
        
        print("✓ Python version OK\n")
    
    def check_dependencies(self):
        """Check if required packages are installed"""
        self.print_step(2, "Checking Dependencies")
        
        required_packages = {
            'flask': 'Flask',
            'pandas': 'pandas',
            'sklearn': 'scikit-learn',
            'numpy': 'numpy',
            'flask_cors': 'flask-cors'
        }
        
        missing_packages = []
        
        for import_name, package_name in required_packages.items():
            try:
                __import__(import_name)
                print(f"✓ {package_name}")
            except ImportError:
                print(f"❌ {package_name} - NOT INSTALLED")
                missing_packages.append(package_name)
        
        if missing_packages:
            print(f"\nMissing packages detected!")
            print("Install them using:")
            print(f"pip install {' '.join(missing_packages)}\n")
            
            response = input("Install missing packages now? (y/n): ").strip().lower()
            if response == 'y':
                self.install_dependencies()
            else:
                print("⚠ Exiting: Please install dependencies first")
                sys.exit(1)
        else:
            print("\n✓ All dependencies installed\n")
    
    def install_dependencies(self):
        """Install required packages"""
        print("\nInstalling dependencies...")
        
        try:
            subprocess.check_call([
                sys.executable, '-m', 'pip', 'install', '-r',
                str(self.project_root / 'requirements.txt')
            ])
            print("✓ Dependencies installed successfully\n")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error installing dependencies: {e}")
            sys.exit(1)
    
    def check_model_files(self):
        """Check if trained model files exist"""
        self.print_step(3, "Checking Trained Model Files")
        
        model_path = self.project_root / 'models' / 'random_forest_model.pkl'
        scaler_path = self.project_root / 'models' / 'scaler.pkl'
        
        model_exists = model_path.exists()
        scaler_exists = scaler_path.exists()
        
        print(f"Model file: {'✓ Found' if model_exists else '❌ Not found'}")
        print(f"Scaler file: {'✓ Found' if scaler_exists else '❌ Not found'}\n")
        
        if not model_exists or not scaler_exists:
            print("⚠ Trained model files not found!")
            print("\nThe model needs to be trained first.")
            response = input("Train model now? (y/n): ").strip().lower()
            if response == 'y':
                self.train_model()
            else:
                print("⚠ Exiting: Model files required for operation")
                sys.exit(1)
        else:
            print("✓ Model files available\n")
    
    def train_model(self):
        """Train the ML model"""
        self.print_step("TRAIN", "Training Machine Learning Model")
        
        train_script = self.project_root / 'train_model.py'
        
        if not train_script.exists():
            print(f"❌ Error: {train_script} not found")
            sys.exit(1)
        
        try:
            print("Starting model training...")
            print("This may take a few minutes...\n")
            
            subprocess.run([
                sys.executable, str(train_script)
            ], check=True)
            
            print("\n✓ Model training completed!\n")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error during model training: {e}")
            sys.exit(1)
    
    def create_directories(self):
        """Create necessary directories"""
        self.print_step(4, "Creating Directories")
        
        directories = [
            'data',
            'models',
            'reports',
            'logs'
        ]
        
        for directory in directories:
            dir_path = self.project_root / directory
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"✓ {directory}/")
        
        print()
    
    def display_menu(self):
        """Display main menu"""
        self.print_header("PHISHING DETECTION SYSTEM - MAIN MENU")
        
        print("Options:")
        print("  1. Start Web Application (http://localhost:5000)")
        print("  2. Train/Update Machine Learning Model")
        print("  3. View Documentation (README.md)")
        print("  4. Exit\n")
        
        choice = input("Select option (1-4): ").strip()
        return choice
    
    def start_web_app(self):
        """Start the Flask web application"""
        self.print_header("STARTING WEB APPLICATION")
        
        print("Starting Flask server...")
        print("Access the application at: http://localhost:5000")
        print("\nPress Ctrl+C to stop the server\n")
        
        app_script = self.project_root / 'src' / 'backend' / 'app.py'
        
        try:
            subprocess.run([
                sys.executable, '-m', 'src.backend.app'
            ], cwd=str(self.project_root))
        except KeyboardInterrupt:
            print("\n\nServer stopped.")
    
    def view_documentation(self):
        """View documentation"""
        readme_path = self.project_root / 'README.md'
        
        if not readme_path.exists():
            print("❌ README.md not found")
            return
        
        print("\n" + "=" * 80)
        print("Documentation (README.md)")
        print("=" * 80 + "\n")
        
        with open(readme_path, 'r', encoding='utf-8') as f:
            content = f.read()
            # Print first 3000 characters to avoid overwhelming output
            print(content[:3000])
            print("\n... (see README.md for full documentation)\n")
    
    def run(self):
        """Run the setup and menu"""
        self.print_header("AI-BASED PHISHING DETECTION SYSTEM")
        print("Initializing...\n")
        
        # Initial setup
        self.check_python_version()
        self.check_dependencies()
        self.check_model_files()
        self.create_directories()
        
        # Main menu loop
        while True:
            choice = self.display_menu()
            
            if choice == '1':
                self.start_web_app()
            elif choice == '2':
                self.train_model()
            elif choice == '3':
                self.view_documentation()
            elif choice == '4':
                print("\nExiting... Goodbye! 👋\n")
                sys.exit(0)
            else:
                print("❌ Invalid option. Please select 1-4\n")


if __name__ == "__main__":
    try:
        setup = PhishingDetectorSetup()
        setup.run()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        sys.exit(1)
