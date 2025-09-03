# 🚀 COMPLETE VS CODE SETUP GUIDE

## Copy and paste these commands step by step:

### Step 1: Extract and Open Project
```bash
# Extract the ZIP file to your desired location
# Navigate to the project directory
cd portfolio_analyzer
code .
```

### Step 2: Install Required VS Code Extensions
Open Command Palette (Ctrl+Shift+P) and run:
```
ext install ms-python.python
ext install ms-python.vscode-pylance  
ext install ms-python.black-formatter
ext install ms-python.pylint
```

### Step 3: Create and Activate Virtual Environment

#### Windows:
```bash
python -m venv venv
venv\\Scripts\\activate
```

#### macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 5: Configure VS Code Python Interpreter
1. Press `Ctrl+Shift+P`
2. Type: `Python: Select Interpreter`
3. Choose: `./venv/Scripts/python.exe` (Windows) or `./venv/bin/python` (macOS/Linux)

### Step 6: Set up Environment Variables
```bash
# Copy template
cp .env.template .env

# Edit .env file with your API keys
# Get keys from:
# - Finnhub: https://finnhub.io/
# - Alpha Vantage: https://www.alphavantage.co/
```

### Step 7: Run Initial Setup
```bash
python setup.py
```

### Step 8: Test the Application
```bash
# Method 1: Using run script
python run.py

# Method 2: Direct streamlit command
streamlit run app.py

# Method 3: Using VS Code debugger
# Press F5 or use Run menu
```

## 🎯 Quick Start Commands (Copy-Paste Ready)

### Complete Setup (Windows):
```bash
python -m venv venv
venv\\Scripts\\activate
pip install --upgrade pip
pip install -r requirements.txt
cp .env.template .env
echo "Edit .env file with your API keys!"
python setup.py
python run.py
```

### Complete Setup (macOS/Linux):
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cp .env.template .env
echo "Edit .env file with your API keys!"
python setup.py
python run.py
```

## 🔧 VS Code Shortcuts Reference

| Action | Windows/Linux | macOS |
|--------|---------------|-------|
| Command Palette | Ctrl+Shift+P | Cmd+Shift+P |
| Terminal | Ctrl+` | Cmd+` |
| Run File | F5 | F5 |
| Debug | Shift+F5 | Shift+F5 |
| New Terminal | Ctrl+Shift+` | Cmd+Shift+` |

## 📋 Checklist

- [ ] VS Code installed
- [ ] Python 3.8+ installed  
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Python interpreter selected in VS Code
- [ ] Environment variables configured
- [ ] Setup script executed successfully
- [ ] Application runs without errors

## 🆘 Troubleshooting

### Python not found:
```bash
# Check Python installation
python --version
python3 --version
```

### Virtual environment issues:
```bash
# Remove and recreate
rm -rf venv
python -m venv venv
```

### Module import errors:
```bash
# Ensure correct interpreter
# VS Code: Ctrl+Shift+P > Python: Select Interpreter
```

### API errors:
- Check .env file has correct API keys
- Verify internet connection
- Check API rate limits

🎉 You're ready to analyze stocks and portfolios!
