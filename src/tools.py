import yfinance as yf
from duckduckgo_search import DDGS

def get_stock_price(ticker: str):
    """Fetches the latest closing price and currency."""
    try:
        stock = yf.Ticker(ticker)
        history = stock.history(period="1d")
        
        if history.empty:
            return {"error": "Ticker not found or no data available."}
        
        current_price = history['Close'].iloc[-1]
        info = stock.info
        currency = info.get('currency', 'USD')
        
        return {
            "ticker": ticker.upper(),
            "price": round(current_price, 2),
            "currency": currency
        }
    except Exception as e:
        return {"error": str(e)}

def get_company_news(ticker: str):
    """Searches for the latest news."""
    try:
        search_query = f"{ticker} stock news"
        results = list(DDGS().news(keywords=search_query, region='wt-wt', safesearch='off', max_results=5))
        
        if not results:
            return f"No news found for {ticker}."

        formatted_news = ""
        for i, result in enumerate(results):
            title = result.get('title', 'No Title')
            source = result.get('source', 'Unknown Source')
            body = result.get('body', 'No Snippet')
            link = result.get('url', result.get('href', '#'))
            formatted_news += f"{i+1}. {title}\n   Source: {source}\n   Summary: {body}\n   Link: {link}\n\n"
            
        return formatted_news
    except Exception as e:
        return f"Error fetching news: {str(e)}"

def get_price_history(ticker: str):
    """Fetches historical price data for plotting."""
    try:
        stock = yf.Ticker(ticker)
        history = stock.history(period="6mo")
        if history.empty:
            return None
        return history[['Close']]
    except Exception:
        return None

def get_financial_fundamentals(ticker: str):
    """
    Fetches key financial ratios. 
    Now SMART enough to handle both Companies (AAPL) and ETFs (VOO).
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        # 1. Try to get standard Company Data
        pe_ratio = info.get("trailingPE")
        market_cap = info.get("marketCap")
        
        # 2. If standard data is missing, it might be an ETF. Get ETF Data.
        if pe_ratio is None:
            # ETF specific keys
            data = {
                "type": "ETF / Fund",
                "yield": info.get("yield", "N/A"),
                "ytd_return": info.get("ytdReturn", "N/A"),
                "expense_ratio": info.get("annualReportExpenseRatio", "N/A"),
                "net_assets": info.get("totalAssets", "N/A"),
                "category": info.get("category", "N/A"),
                "52_week_high": info.get("fiftyTwoWeekHigh", "N/A"),
                "52_week_low": info.get("fiftyTwoWeekLow", "N/A")
            }
        else:
            # Standard Company keys
            data = {
                "type": "Company Stock",
                "market_cap": market_cap,
                "pe_ratio": pe_ratio,
                "forward_pe": info.get("forwardPE", "N/A"),
                "revenue_growth": info.get("revenueGrowth", "N/A"),
                "profit_margins": info.get("profitMargins", "N/A"),
                "52_week_high": info.get("fiftyTwoWeekHigh", "N/A"),
                "52_week_low": info.get("fiftyTwoWeekLow", "N/A")
            }
        
        return str(data)
    except Exception as e:
        return f"Error fetching fundamentals: {str(e)}"

if __name__ == "__main__":
    # Test VOO specifically to prove it works
    print(get_financial_fundamentals("VOO"))