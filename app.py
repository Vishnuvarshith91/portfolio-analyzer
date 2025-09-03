import streamlit as st
import asyncio
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px
from datetime import datetime, timedelta
import json
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.client.mcp_client import PortfolioMCPClient
from src.config.config import Config

# Configure Streamlit page
st.set_page_config(
    page_title="Portfolio Analyzer",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for responsive design
st.markdown("""
<style>
    .reportview-container {
        margin-top: -2em;
    }
    .stDeployButton {display:none;}
    .stDecoration {display:none;}

    /* Mobile responsive */
    @media (max-width: 768px) {
        .stColumns > div {
            min-width: 100% !important;
            margin-bottom: 1rem;
        }
    }

    /* Metric cards */
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
    }

    /* Status indicators */
    .status-buy { color: #00C851; font-weight: bold; }
    .status-sell { color: #FF4444; font-weight: bold; }
    .status-hold { color: #FF8800; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

class PortfolioAnalyzerApp:
    """Main Streamlit application for Portfolio Analysis"""

    def __init__(self):
        self.client = None
        self.initialize_session_state()

    def initialize_session_state(self):
        """Initialize Streamlit session state"""
        if 'portfolio_data' not in st.session_state:
            st.session_state.portfolio_data = None
        if 'selected_stocks' not in st.session_state:
            st.session_state.selected_stocks = []
        if 'analysis_cache' not in st.session_state:
            st.session_state.analysis_cache = {}

    async def get_mcp_client(self):
        """Get or create MCP client"""
        if self.client is None:
            self.client = PortfolioMCPClient()
            await self.client.connect()
        return self.client

    def run_async(self, coro):
        """Run async function in Streamlit"""
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)

        return loop.run_until_complete(coro)

    def render_header(self):
        """Render application header"""
        st.title("🏦 Portfolio Analyzer")
        st.markdown("*AI-Powered Stock Analysis & Portfolio Management*")
        st.markdown("---")

    def render_sidebar(self):
        """Render sidebar with controls"""
        with st.sidebar:
            st.header("📊 Controls")

            # Stock analysis section
            st.subheader("Stock Analysis")
            symbol = st.text_input("Enter Stock Symbol", placeholder="e.g., AAPL", key="stock_symbol")

            if st.button("Analyze Stock", type="primary"):
                if symbol:
                    self.analyze_single_stock(symbol.upper())
                else:
                    st.error("Please enter a stock symbol")

            st.markdown("---")

            # Portfolio management section
            st.subheader("Portfolio Management")

            # Sample portfolio for demo
            if st.button("Load Sample Portfolio"):
                sample_holdings = [
                    {"symbol": "AAPL", "shares": 10},
                    {"symbol": "GOOGL", "shares": 5},
                    {"symbol": "MSFT", "shares": 8},
                    {"symbol": "TSLA", "shares": 3}
                ]
                self.update_portfolio(sample_holdings)

            if st.button("Analyze Portfolio"):
                self.analyze_portfolio()

            st.markdown("---")

            # Settings
            st.subheader("⚙️ Settings")
            st.selectbox("Risk Tolerance", ["Conservative", "Moderate", "Aggressive"], index=1)
            st.selectbox("Time Horizon", ["Short-term", "Medium-term", "Long-term"], index=1)

    def analyze_single_stock(self, symbol: str):
        """Analyze a single stock"""
        with st.spinner(f"Analyzing {symbol}..."):
            try:
                client = self.run_async(self.get_mcp_client())
                result = self.run_async(client.analyze_stock(symbol))

                if result.get('success'):
                    st.session_state.analysis_cache[symbol] = result['data']
                    st.success(f"Analysis complete for {symbol}")
                    self.render_stock_analysis(result['data'])
                else:
                    st.error(f"Failed to analyze {symbol}: {result.get('error', 'Unknown error')}")

            except Exception as e:
                st.error(f"Error analyzing stock: {str(e)}")

    def update_portfolio(self, holdings: list):
        """Update portfolio holdings"""
        with st.spinner("Updating portfolio..."):
            try:
                client = self.run_async(self.get_mcp_client())
                result = self.run_async(client.update_portfolio(holdings))

                if result.get('success'):
                    st.session_state.portfolio_data = result['data']
                    st.success("Portfolio updated successfully!")
                else:
                    st.error(f"Failed to update portfolio: {result.get('error', 'Unknown error')}")

            except Exception as e:
                st.error(f"Error updating portfolio: {str(e)}")

    def analyze_portfolio(self):
        """Analyze current portfolio"""
        with st.spinner("Analyzing portfolio..."):
            try:
                client = self.run_async(self.get_mcp_client())
                result = self.run_async(client.get_portfolio_analysis())

                if result.get('success'):
                    self.render_portfolio_analysis(result['data'])
                else:
                    st.error(f"Failed to analyze portfolio: {result.get('error', 'Unknown error')}")

            except Exception as e:
                st.error(f"Error analyzing portfolio: {str(e)}")

    def render_stock_analysis(self, analysis_data: dict):
        """Render stock analysis results"""
        symbol = analysis_data.get('symbol', 'Unknown')
        current_data = analysis_data.get('current_data', {})
        indicators = analysis_data.get('technical_indicators', {})
        signals = analysis_data.get('trading_signals', {})
        ai_analysis = analysis_data.get('ai_analysis', {})

        st.subheader(f"📈 Analysis: {symbol}")

        # Current price and change
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            price = current_data.get('price', 0)
            st.metric("Current Price", f"${price:.2f}")

        with col2:
            change = current_data.get('change', 0)
            change_pct = current_data.get('change_percent', 0)
            st.metric("Daily Change", f"${change:.2f}", f"{change_pct:.2f}%")

        with col3:
            volume = current_data.get('volume', 0)
            st.metric("Volume", f"{volume:,}")

        with col4:
            market_cap = current_data.get('market_cap', 0)
            if market_cap:
                st.metric("Market Cap", f"${market_cap/1000:.1f}B")

        # Technical indicators
        st.subheader("🔧 Technical Indicators")

        col1, col2, col3 = st.columns(3)

        with col1:
            rsi = indicators.get('rsi')
            if rsi:
                rsi_color = "🟢" if rsi < 30 else "🔴" if rsi > 70 else "🟡"
                st.metric("RSI", f"{rsi:.1f}", help="Relative Strength Index")
                st.markdown(f"{rsi_color} {self.get_rsi_interpretation(rsi)}")

        with col2:
            macd = indicators.get('macd')
            macd_signal = indicators.get('signal')
            if macd and macd_signal:
                trend = "↗️" if macd > macd_signal else "↘️"
                st.metric("MACD", f"{macd:.3f}", help="Moving Average Convergence Divergence")
                st.markdown(f"{trend} {'Bullish' if macd > macd_signal else 'Bearish'}")

        with col3:
            sma_20 = indicators.get('sma_20')
            if sma_20:
                trend = "↗️" if price > sma_20 else "↘️"
                st.metric("SMA 20", f"${sma_20:.2f}", help="20-day Simple Moving Average")
                st.markdown(f"{trend} Price {'above' if price > sma_20 else 'below'} SMA")

        # AI Analysis
        st.subheader("🤖 AI Analysis")

        col1, col2 = st.columns(2)

        with col1:
            recommendation = ai_analysis.get('recommendation', 'HOLD')
            confidence = ai_analysis.get('confidence', 0) * 100
            risk_level = ai_analysis.get('risk_level', 'MEDIUM')

            # Recommendation with color coding
            rec_color = {"BUY": "🟢", "SELL": "🔴", "HOLD": "🟡"}.get(recommendation, "🟡")
            st.markdown(f"### {rec_color} {recommendation}")
            st.progress(confidence / 100)
            st.caption(f"Confidence: {confidence:.1f}%")
            st.caption(f"Risk Level: {risk_level}")

        with col2:
            reasoning = ai_analysis.get('reasoning', 'No reasoning provided')
            st.markdown("**Reasoning:**")
            st.write(reasoning)

            target_price = ai_analysis.get('target_price')
            stop_loss = ai_analysis.get('stop_loss')

            if target_price:
                st.write(f"🎯 Target Price: ${target_price:.2f}")
            if stop_loss:
                st.write(f"🛑 Stop Loss: ${stop_loss:.2f}")

        # Trading signals
        st.subheader("📊 Trading Signals")
        signals_df = pd.DataFrame([
            {"Indicator": "RSI", "Signal": signals.get('rsi_signal', 'N/A')},
            {"Indicator": "MACD", "Signal": signals.get('macd_signal', 'N/A')},
            {"Indicator": "Bollinger Bands", "Signal": signals.get('bb_signal', 'N/A')},
            {"Indicator": "Moving Average", "Signal": signals.get('ma_signal', 'N/A')}
        ])

        # Color code signals
        def color_signals(val):
            if val == 'BUY':
                return 'background-color: #d4edda; color: #155724'
            elif val == 'SELL':
                return 'background-color: #f8d7da; color: #721c24'
            elif val == 'HOLD':
                return 'background-color: #fff3cd; color: #856404'
            return ''

        styled_df = signals_df.style.applymap(color_signals, subset=['Signal'])
        st.dataframe(styled_df, use_container_width=True)

    def render_portfolio_analysis(self, analysis_data: dict):
        """Render portfolio analysis results"""
        portfolio_summary = analysis_data.get('portfolio_summary', {})
        portfolio_analysis = analysis_data.get('portfolio_analysis', {})
        holdings_analysis = analysis_data.get('holdings_analysis', [])

        st.subheader("💼 Portfolio Analysis")

        # Portfolio summary
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            total_value = portfolio_summary.get('total_value', 0)
            st.metric("Total Value", f"${total_value:,.2f}")

        with col2:
            total_change = portfolio_summary.get('total_change', 0)
            total_change_pct = portfolio_summary.get('total_change_percent', 0)
            st.metric("Daily P/L", f"${total_change:,.2f}", f"{total_change_pct:.2f}%")

        with col3:
            holdings = portfolio_summary.get('holdings', [])
            st.metric("Positions", len(holdings))

        with col4:
            diversification = portfolio_analysis.get('diversification_score', 0) * 100
            st.metric("Diversification", f"{diversification:.0f}%")

        # Portfolio composition chart
        if holdings:
            st.subheader("📊 Portfolio Composition")

            # Create pie chart
            symbols = [h.get('symbol', '') for h in holdings]
            values = [h.get('position_value', 0) for h in holdings]

            fig = px.pie(
                values=values,
                names=symbols,
                title="Portfolio Allocation"
            )
            fig.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig, use_container_width=True)

        # AI recommendations
        st.subheader("🤖 Portfolio Recommendations")

        overall_rec = portfolio_analysis.get('overall_recommendation', 'HOLD')
        risk_assessment = portfolio_analysis.get('risk_assessment', 'MEDIUM')
        recommendations = portfolio_analysis.get('recommendations', [])

        col1, col2 = st.columns(2)

        with col1:
            rec_color = {"BUY": "🟢", "SELL": "🔴", "HOLD": "🟡", "REBALANCE": "🔵"}.get(overall_rec, "🟡")
            st.markdown(f"### {rec_color} {overall_rec}")
            st.caption(f"Risk Assessment: {risk_assessment}")

        with col2:
            st.markdown("**Recommendations:**")
            for rec in recommendations:
                st.write(f"• {rec}")

    def get_rsi_interpretation(self, rsi: float) -> str:
        """Get RSI interpretation"""
        if rsi < 30:
            return "Oversold - Potential buy signal"
        elif rsi > 70:
            return "Overbought - Potential sell signal"
        else:
            return "Neutral territory"

    def render_main_content(self):
        """Render main content area"""
        if not st.session_state.analysis_cache and not st.session_state.portfolio_data:
            st.markdown("""
            ## Welcome to Portfolio Analyzer! 👋

            Get started by:
            1. **Analyzing a stock** - Enter a symbol in the sidebar
            2. **Loading a sample portfolio** - Click the button in the sidebar
            3. **Creating your own portfolio** - Add your holdings

            ### Features:
            - 📈 Real-time stock data analysis
            - 🤖 AI-powered investment recommendations
            - 📊 Technical indicator analysis
            - 💼 Portfolio performance tracking
            - 🎯 Risk assessment and management
            """)
        else:
            # Show cached analysis or portfolio data
            tabs = st.tabs(["Stock Analysis", "Portfolio Overview"])

            with tabs[0]:
                if st.session_state.analysis_cache:
                    for symbol, data in st.session_state.analysis_cache.items():
                        self.render_stock_analysis(data)
                else:
                    st.info("No stock analysis available. Analyze a stock using the sidebar.")

            with tabs[1]:
                if st.session_state.portfolio_data:
                    # Show basic portfolio info
                    st.subheader("💼 Current Portfolio")
                    portfolio = st.session_state.portfolio_data

                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Total Value", f"${portfolio.get('total_value', 0):,.2f}")
                    with col2:
                        st.metric("Daily Change", f"${portfolio.get('total_change', 0):,.2f}")
                    with col3:
                        st.metric("Holdings", len(portfolio.get('holdings', [])))

                    # Holdings table
                    holdings = portfolio.get('holdings', [])
                    if holdings:
                        df = pd.DataFrame(holdings)
                        st.dataframe(df, use_container_width=True)
                else:
                    st.info("No portfolio data available. Load or create a portfolio using the sidebar.")

    def run(self):
        """Run the Streamlit application"""
        self.render_header()
        self.render_sidebar()
        self.render_main_content()

# Create and run the app
if __name__ == "__main__":
    app = PortfolioAnalyzerApp()
    app.run()
