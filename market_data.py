import yfinance as yf
import pandas as pd

class MarketData:
    def __init__(self, ticker):
        self.ticker = ticker

    def fetch_historical_data(self, period="1mo", interval="1d"):
        """
        Fetches historical market data and returns a clean Pandas DataFrame.
        """
        print(f"Fetching data for {self.ticker}...")
        data = yf.download(self.ticker, period=period, interval=interval, progress=False)
        
        # Clean up the DataFrame headers if yfinance returns a MultiIndex
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.droplevel(1)
            
        # Ensure we only keep the essential columns for quantitative analysis
        clean_df = data[['Open', 'High', 'Low', 'Close', 'Volume']].copy()
        
        # Drop any empty rows to prevent mathematical errors downstream
        clean_df.dropna(inplace=True)
        return clean_df

# --- Test the Foundation ---
if __name__ == "__main__":
    # Using Reliance Industries on the NSE as our test case
    reliance_data = MarketData("RELIANCE.NS")
    
    df = reliance_data.fetch_historical_data(period="5d", interval="1d")
    print("\n--- Cleaned Market Data ---")
    print(df)