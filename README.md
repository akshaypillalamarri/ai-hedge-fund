# 📈 AI Hedge Fund Agent

An autonomous multi-agent system that acts as a personal Hedge Fund Analyst. It uses **Google Gemini 2.0** to research stock prices, read news, analyze fundamentals, and write professional investment memos.

## 🚀 Features

- **Multi-Agent Architecture:** Simulates a real financial team (Technical Analyst + Fundamental Analyst + Portfolio Manager).
- **Tool Use (Function Calling):** The AI autonomously decides when to fetch prices, news, or financial ratios.
- **Live Data:** Connects to Yahoo Finance and DuckDuckGo for real-time market data.
- **Persistent Memory:** Uses SQLite to save and retrieve past analysis reports.
- **Interactive UI:** Built with Streamlit for easy user interaction and data visualization.

## 🛠️ Tech Stack

- **AI:** Google Gemini 2.0 Flash (via `google-genai` SDK)
- **Backend:** Python 3.10+
- **Frontend:** Streamlit
- **Data:** yfinance, DuckDuckGo Search
- **Database:** SQLite

## 📸 Demo

_(Insert a screenshot of your Streamlit dashboard here)_

## 📦 How to Run

1.  Clone the repo
2.  Install dependencies: `pip install -r requirements.txt`
3.  Add your API key to `.env`: `GEMINI_API_KEY=your_key`
4.  Run the app: `streamlit run main.py`

Option A (AI Engineer Focus):

Autonomous Hedge Fund Agent | Python, Gemini 2.0, LangChain, Streamlit

Architected a multi-agent orchestration system using Gemini 2.0 Flash to analyze real-time financial markets.

Implemented Function Calling (Tool Use) to enable LLMs to autonomously fetch live stock data, news, and financial statements via API.

Built a specialized "Team of Agents" (Technical, Fundamental, and Manager) to simulate institutional investment workflows.

Deployed a Streamlit dashboard with persistent SQLite memory and interactive data visualization for end-user reporting.

Option B (Software Developer Focus):

AI-Powered Financial Analytics Platform | Python, SQL, APIs

Developed a full-stack data analysis tool integrating Google Gemini API for automated investment report generation.

Engineered a modular backend with Python (Pydantic) to validate data streams from Yahoo Finance and DuckDuckGo.

Integrated SQLite for session persistence and historical data tracking, reducing redundant API calls.

Designed a responsive frontend using Streamlit, featuring real-time charting and asynchronous data processing.
