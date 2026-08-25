import time
from market_data import MarketData
from strategy import TechnicalStrategy
from ai_explainer import AIExplainer
from database import TradingDatabase

def run_trading_bot(ticker="RELIANCE.NS"):
    print(f"--- INITIATING TRADING BOT FOR {ticker} ---")
    
    # 1. Fetch Market Data
    feed = MarketData(ticker)
    raw_data = feed.fetch_historical_data(period="6mo", interval="1d")
    
    # 2. Run Strategy
    print("Calculating technical indicators...")
    strategy = TechnicalStrategy(raw_data)
    signal_data = strategy.evaluate_signal()
    
    # 3. Generate AI Rationale
    explainer = AIExplainer(model_name="llama3.2", temperature=0.3)
    ai_rationale = explainer.generate_explanation(ticker, signal_data)
    
    # Add the AI rationale into the signal dictionary
    signal_data["ai_explanation"] = ai_rationale
    
    # 4. Log to Database
    db = TradingDatabase()
    db.log_signal(ticker, signal_data)
    
    print("\n--- FINAL PIPELINE OUTPUT ---")
    print(f"Action: {signal_data['action']} @ ₹{signal_data['price']}")
    print(f"AI Insight: {ai_rationale}")
    print("--- EXECUTION COMPLETE ---\n")

if __name__ == "__main__":
    # You can easily loop through multiple stocks here
    target_stocks = ["RELIANCE.NS", "TCS.NS", "HDFCBANK.NS"]
    
    for stock in target_stocks:
        run_trading_bot(stock)
        time.sleep(2) # Brief pause so we don't overwhelm the system