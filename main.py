import streamlit as st
from src.agents import hedge_fund_manager
from src.tools import get_price_history
from src.database import init_db, save_analysis, get_recent_analyses

# 1. Initialize Database on startup
init_db()

# 2. Page Config
st.set_page_config(page_title="AI Hedge Fund", page_icon="📈", layout="wide")
st.title("📈 AI Hedge Fund Agent")

# 3. Sidebar
with st.sidebar:
    st.header("Input")
    ticker = st.text_input("Enter Stock Ticker:", value="AAPL").upper()
    analyze_btn = st.button("Generate Analysis")
    
    st.markdown("---")
    st.markdown("**History:**")
    # Show history in sidebar
    history = get_recent_analyses()
    for date, hist_ticker, _ in history:
        st.caption(f"{date} - {hist_ticker}")

# 4. Main Layout
col1, col2 = st.columns([2, 1])

with col1:
    if ticker:
        st.subheader(f"{ticker} Price History")
        history_df = get_price_history(ticker)
        if history_df is not None:
            st.line_chart(history_df)

with col2:
    st.subheader("AI Analysis")
    if analyze_btn:
        with st.spinner(f"Agents are researching {ticker}..."):
            try:
                # Run the AI
                result = hedge_fund_manager(ticker)
                
                # SAVE to Database
                save_analysis(ticker, result)
                
                # Show Result
                st.success("Analysis Complete & Saved!")
                st.markdown(result)
                
            except Exception as e:
                st.error(f"Error: {e}")

# 5. Review Section (Below the fold)
st.markdown("---")
st.subheader("📂 Recent Research Reports")

# Display past reports in expandable boxes
for date, hist_ticker, report in history:
    with st.expander(f"Report for {hist_ticker} ({date})"):
        st.markdown(report)