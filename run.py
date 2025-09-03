#!/usr/bin/env python3
"""
Quick run script for Portfolio Analyzer
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    """Main function to run the application"""

    # Check if virtual environment exists
    venv_path = Path("venv")
    if not venv_path.exists():
        print("❌ Virtual environment not found!")
        print("Please run: python setup.py")
        return

    # Determine the correct python path
    if os.name == 'nt':  # Windows
        python_path = "venv\\Scripts\\python.exe"
    else:  # macOS/Linux
        python_path = "venv/bin/python"

    # Check if python exists in venv
    if not Path(python_path).exists():
        print("❌ Python interpreter not found in virtual environment!")
        print("Please run: python setup.py")
        return

    print("🚀 Starting Portfolio Analyzer...")
    print("📊 Opening browser at http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop")

    # Run streamlit
    try:
        subprocess.run([python_path, "-m", "streamlit", "run", "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Application stopped")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running application: {e}")
        print("\nTry running: python setup.py")

if __name__ == "__main__":
    main()
