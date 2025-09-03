#!/usr/bin/env python3
"""
Setup script for Portfolio Analyzer
This script helps set up the environment and download required models.
"""

import os
import subprocess
import sys
import requests
import shutil
from pathlib import Path

def run_command(command, description=""):
    """Run a shell command"""
    print(f"\n{'='*50}")
    print(f"📌 {description}")
    print(f"{'='*50}")
    print(f"Running: {command}")

    result = subprocess.run(command, shell=True, capture_output=True, text=True)

    if result.returncode == 0:
        print("✅ Success!")
        if result.stdout:
            print(result.stdout)
    else:
        print("❌ Error!")
        if result.stderr:
            print(result.stderr)
        return False
    return True

def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} is not compatible")
        print("Please upgrade to Python 3.8 or higher")
        return False

def create_virtual_environment():
    """Create Python virtual environment"""
    venv_path = Path("venv")

    if venv_path.exists():
        print("📁 Virtual environment already exists")
        return True

    return run_command("python -m venv venv", "Creating virtual environment")

def install_requirements():
    """Install Python requirements"""
    # Determine the correct pip path based on OS
    if os.name == 'nt':  # Windows
        pip_path = "venv\\Scripts\\pip"
        python_path = "venv\\Scripts\\python"
    else:  # macOS/Linux
        pip_path = "venv/bin/pip"
        python_path = "venv/bin/python"

    commands = [
        f"{pip_path} install --upgrade pip",
        f"{pip_path} install -r requirements.txt"
    ]

    for cmd in commands:
        if not run_command(cmd, f"Installing dependencies"):
            return False

    return True

def create_directories():
    """Create necessary directories"""
    directories = [
        "data",
        "models", 
        "logs",
        "exports"
    ]

    print("\n📁 Creating directories...")
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created {directory}/")

    return True

def download_sample_model():
    """Download a sample FinGPT model (mock for demo)"""
    print("\n🤖 Setting up AI model...")
    models_dir = Path("models")
    model_file = models_dir / "FinGPT-v3.1.gguf"

    if model_file.exists():
        print("✅ Model already exists")
        return True

    # Create a placeholder model file for demo
    print("📝 Creating placeholder model file...")
    model_file.write_text("# Placeholder for FinGPT model\n# In production, download from Hugging Face or other source\n")
    print("✅ Placeholder model created")

    print("\n💡 To use a real model:")
    print("1. Download FinGPT model from Hugging Face")
    print("2. Place the .gguf file in the models/ directory")
    print("3. Update the model path in src/config/config.py")

    return True

def create_env_file():
    """Create .env file from template"""
    env_file = Path(".env")
    template_file = Path(".env.template")

    if env_file.exists():
        print("\n🔑 .env file already exists")
        return True

    if template_file.exists():
        print("\n🔑 Creating .env file from template...")
        shutil.copy(template_file, env_file)
        print("✅ Created .env file")
        print("\n⚠️  IMPORTANT: Edit .env file and add your API keys!")
        print("   - Get Finnhub API key from: https://finnhub.io/")
        print("   - Get Alpha Vantage key from: https://www.alphavantage.co/")
        return True

    return False

def run_tests():
    """Run basic tests to verify setup"""
    print("\n🧪 Running basic tests...")

    # Determine the correct python path based on OS
    if os.name == 'nt':  # Windows
        python_path = "venv\\Scripts\\python"
    else:  # macOS/Linux
        python_path = "venv/bin/python"

    test_commands = [
        f"{python_path} -c \"import sqlite3; print('✅ SQLite available')\"",
        f"{python_path} -c \"import pandas; print('✅ Pandas available')\"",
        f"{python_path} -c \"import streamlit; print('✅ Streamlit available')\"",
    ]

    all_passed = True
    for cmd in test_commands:
        if not run_command(cmd, "Testing dependencies"):
            all_passed = False

    return all_passed

def main():
    """Main setup function"""
    print("🚀 Portfolio Analyzer Setup")
    print("=" * 50)

    steps = [
        ("Checking Python version", check_python_version),
        ("Creating virtual environment", create_virtual_environment),
        ("Installing requirements", install_requirements),
        ("Creating directories", create_directories),
        ("Setting up AI model", download_sample_model),
        ("Creating environment file", create_env_file),
        ("Running tests", run_tests)
    ]

    failed_steps = []

    for step_name, step_function in steps:
        print(f"\n📌 {step_name}...")
        if not step_function():
            failed_steps.append(step_name)
            print(f"❌ Failed: {step_name}")
        else:
            print(f"✅ Completed: {step_name}")

    print("\n" + "=" * 50)
    if failed_steps:
        print("❌ Setup completed with errors:")
        for step in failed_steps:
            print(f"   - {step}")
        print("\nPlease resolve the errors and run setup again.")
    else:
        print("🎉 Setup completed successfully!")
        print("\nNext steps:")
        print("1. Edit .env file with your API keys")
        print("2. Run: python app.py (or streamlit run app.py)")
        print("3. Open browser to http://localhost:8501")

    print("=" * 50)

if __name__ == "__main__":
    main()
