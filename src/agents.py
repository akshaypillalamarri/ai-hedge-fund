import os
import datetime
from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.tools import get_stock_price, get_company_news, get_financial_fundamentals

# 1. Setup
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# Define the tools available
tools = [get_stock_price, get_company_news, get_financial_fundamentals]

# Get today's date
today = datetime.datetime.now().strftime("%Y-%m-%d")

def analyst_technical(ticker):
    """
    AGENT 1: The Technical Analyst.
    """
    print(f"   📈 Technical Analyst is looking at {ticker}...")
    
    prompt = f"""
    You are a Technical Analyst. Today is {today}.
    
    TASK:
    1. Call 'get_stock_price' for {ticker}.
    2. Call 'get_financial_fundamentals' for {ticker} (look for 52-week High/Low).
    
    CRITICAL RULES:
    - You are ONLY allowed to analyze {ticker}.
    - DO NOT mention AAPL, TSLA, or any other stock.
    - If the tools return "N/A" or errors, explicitly state: "Technical data is unavailable for {ticker}."
    """
    
    response = client.models.generate_content(
        model='gemini-2.0-flash',
        contents=prompt,
        config=types.GenerateContentConfig(tools=tools)
    )
    return response.text

def analyst_fundamental(ticker):
    """
    AGENT 2: The Fundamental Analyst.
    """
    print(f"   📰 Fundamental Analyst is reading about {ticker}...")
    
    prompt = f"""
    You are a Fundamental Analyst. Today is {today}.
    
    TASK:
    1. Get News and Fundamentals for {ticker}.
    2. Note: If it is an ETF (like VOO), look for 'Yield' and 'Expense Ratio' instead of P/E.
    
    CRITICAL RULES:
    - You are ONLY allowed to analyze {ticker}.
    - If news is missing, say "No recent news found."
    - DO NOT make up news from other companies.
    """
    
    response = client.models.generate_content(
        model='gemini-2.0-flash',
        contents=prompt,
        config=types.GenerateContentConfig(tools=tools)
    )
    return response.text

def hedge_fund_manager(ticker):
    """
    AGENT 3: The Boss.
    """
    print(f"\n🔔 Calling the Hedge Fund Team for {ticker}...")
    
    # 1. Get reports from the sub-agents
    tech_report = analyst_technical(ticker)
    fund_report = analyst_fundamental(ticker)
    
    print("\n   🤔 Portfolio Manager is thinking...")
    
    # 2. Synthesize the final decision
    final_prompt = f"""
    You are a Portfolio Manager. Today is {today}.
    
    REPORT A (TECHNICAL):
    {tech_report}
    
    REPORT B (FUNDAMENTAL):
    {fund_report}
    
    YOUR TASK:
    Write a Professional Investment Memo for {ticker}.
    - Header: Date ({today}), Subject: {ticker} Analysis.
    - Section 1: Technical Outlook.
    - Section 2: Fundamental Outlook.
    - Final Verdict: Buy, Sell, or Hold.
    
    IMPORTANT:
    - If the reports say "Data Unavailable," admit it. Do not hallucinate.
    """
    
    response = client.models.generate_content(
        model='gemini-2.0-flash',
        contents=final_prompt
    )
    return response.text

# --- TEST AREA ---
if __name__ == "__main__":
    ticker = "VOO"
    print(hedge_fund_manager(ticker))