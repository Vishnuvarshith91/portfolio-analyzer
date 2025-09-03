# Portfolio Analyzer 📈

A comprehensive AI-powered portfolio analysis application built with MCP (Model Context Protocol) workflow, featuring real-time stock data, technical analysis, and offline AI predictions.

## 🚀 Features

- **Real-time Stock Data**: Integration with Finnhub and Alpha Vantage APIs
- **AI-Powered Analysis**: Offline LLM analysis using FinGPT/GPT4All
- **Technical Indicators**: RSI, MACD, Moving Averages, Bollinger Bands
- **Portfolio Management**: Track and analyze your investment portfolio
- **Cross-Platform**: Responsive UI that works on mobile and desktop
- **MCP Architecture**: Modern client-server protocol for AI applications
- **Offline Operation**: All AI processing happens locally

## 📋 Requirements

- Python 3.8 or higher
- VS Code (recommended)
- 8GB RAM minimum (16GB recommended for LLM)
- Internet connection for stock data APIs

## 🛠️ Complete VS Code Setup Guide

### Step 1: Install Prerequisites

1. **Install Python 3.8+**
   - Windows: Download from [python.org](https://python.org)
   - macOS: `brew install python` or download from python.org
   - Linux: `sudo apt install python3 python3-pip python3-venv`

2. **Install VS Code**
   - Download from [code.visualstudio.com](https://code.visualstudio.com)

3. **Install VS Code Extensions**
   - Open VS Code
   - Go to Extensions (Ctrl+Shift+X)
   - Install these essential extensions:
     - **Python** (by Microsoft)
     - **Python Extension Pack** (by Don Jayamanne)
     - **Pylance** (by Microsoft) 
     - **Python Docstring Generator** (by Nils Werner)
     - **GitLens** (by GitKraken) - optional but recommended

### Step 2: Open Project in VS Code

```bash
# Extract the ZIP file to your desired location
# Open VS Code in the project directory
cd portfolio_analyzer
code .
```

### Step 3: Set Up Python Environment

#### Option A: Using VS Code Command Palette (Recommended)

1. **Open Command Palette**: `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (macOS)
2. **Type**: `Python: Create Environment`
3. **Select**: `Venv`
4. **Choose Python Interpreter**: Select Python 3.8+ from the list
5. **Select requirements file**: Choose `requirements.txt` when prompted

#### Option B: Manual Setup

1. **Open Terminal in VS Code**: `Ctrl+` ` (backtick) or `View > Terminal`

2. **Create Virtual Environment**:
   ```bash
   # Windows
   python -m venv venv

   # macOS/Linux  
   python3 -m venv venv
   ```

3. **Activate Virtual Environment**:
   ```bash
   # Windows
   venv\\Scripts\\activate

   # macOS/Linux
   source venv/bin/activate
   ```

4. **Install Dependencies**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

### Step 4: Configure Environment Variables

1. **Copy environment template**:
   ```bash
   cp .env.template .env
   ```

2. **Edit .env file in VS Code**:
   - Open `.env` file
   - Add your API keys:
   ```env
   FINNHUB_API_KEY=your_actual_finnhub_api_key
   ALPHA_VANTAGE_API_KEY=your_actual_alpha_vantage_api_key
   ```

3. **Get API Keys**:
   - **Finnhub**: Register at [finnhub.io](https://finnhub.io/) (Free tier: 60 calls/minute)
   - **Alpha Vantage**: Register at [alphavantage.co](https://www.alphavantage.co/) (Free tier: 25 calls/day)

### Step 5: Run Initial Setup

```bash
python setup.py
```

### Step 6: Launch the Application

```bash
# Quick run script
python run.py

# Or direct streamlit command
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## 🎯 Usage Guide

### Basic Stock Analysis

1. **Enter Stock Symbol**: Use the sidebar to enter a symbol (e.g., AAPL)
2. **Click "Analyze Stock"**: Get comprehensive analysis including:
   - Current price and metrics
   - Technical indicators (RSI, MACD, etc.)
   - AI-powered recommendations
   - Trading signals

### Portfolio Management

1. **Load Sample Portfolio**: Click the button to load demo data
2. **Add Your Holdings**: Create custom portfolio with your stocks
3. **Analyze Portfolio**: Get overall portfolio analysis and recommendations

### Understanding Results

- **🟢 Green**: Buy signals/positive indicators
- **🔴 Red**: Sell signals/negative indicators  
- **🟡 Yellow**: Hold/neutral signals
- **Confidence %**: AI confidence in recommendations
- **Risk Level**: LOW/MEDIUM/HIGH risk assessment

## 📁 Project Structure

```
portfolio_analyzer/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── setup.py                       # Setup script
├── run.py                         # Quick launch script
├── .env.template                  # Environment template
│
├── src/                          # Source code
│   ├── config/
│   │   └── config.py            # Configuration settings
│   ├── models/
│   │   └── data_models.py       # Data structures
│   ├── utils/
│   │   ├── api_client.py        # API integrations
│   │   ├── database.py          # Database operations
│   │   ├── indicators.py        # Technical analysis
│   │   └── ai_analyzer.py       # AI analysis engine
│   ├── servers/
│   │   └── portfolio_server.py  # MCP server
│   └── client/
│       └── mcp_client.py        # MCP client
│
├── data/                        # Database and data files
├── models/                      # AI model files
├── logs/                        # Application logs
├── tests/                       # Test files
└── .vscode/                     # VS Code configuration
```

## 🐛 Troubleshooting

### Common Issues

#### Python Environment Issues
```bash
# If VS Code doesn't detect virtual environment
Ctrl+Shift+P -> "Python: Select Interpreter" -> Choose venv/Scripts/python.exe
```

#### Module Import Errors
```bash
# Ensure virtual environment is activated
pip install -r requirements.txt
```

#### API Connection Issues
- Check `.env` file has correct API keys
- Verify internet connection
- Check API rate limits (Finnhub: 60/min, Alpha Vantage: 25/day)

#### Database Errors
```bash
# Reset database
rm -f data/portfolio.db
python setup.py
```

## 🔒 Security Notes

- **API Keys**: Never commit `.env` file to version control
- **Local Processing**: All AI analysis happens offline
- **Data Privacy**: No personal data sent to external services

## 📈 Performance Features

- **Caching**: Results cached to reduce API calls
- **Rate Limiting**: Automatic API throttling
- **Async Operations**: Non-blocking API requests
- **Responsive UI**: Mobile-optimized interface

## 📄 License

This project is licensed under the MIT License.

---

**Happy Investing! 📈💰**
"# portfolio-analyzer" 
"# portfolio-analyzer" 
"# portfolio-analyzer" 
"# portfolio-analyzer" 
