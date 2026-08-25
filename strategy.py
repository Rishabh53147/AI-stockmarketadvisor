import pandas as pd
import numpy as np

class TechnicalStrategy:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def add_indicators(self):
        """
        Calculates RSI and a 20-period Moving Average on the price data.
        """
        # Calculate 20-day Simple Moving Average (SMA)
        self.df['SMA_20'] = self.df['Close'].rolling(window=20).mean()

        # Calculate 14-period RSI
        delta = self.df['Close'].diff()
        gain = delta.clip(lower=0)
        loss = -1 * delta.clip(upper=0)
        
        avg_gain = gain.rolling(window=14, min_periods=14).mean()
        avg_loss = loss.rolling(window=14, min_periods=14).mean()

        rs = avg_gain / avg_loss
        self.df['RSI_14'] = 100 - (100 / (1 + rs))

        return self.df

    def evaluate_signal(self):
        """
        Evaluates the latest price bar against the strategy rules.
        """
        # Add the technical indicators to the dataset
        self.add_indicators()

        # Look at the most recent completed market bar
        latest = self.df.iloc[-1]
        
        current_price = round(float(latest['Close']), 2)
        current_rsi = round(float(latest['RSI_14']), 2) if not np.isnan(latest['RSI_14']) else None
        current_sma = round(float(latest['SMA_20']), 2) if not np.isnan(latest['SMA_20']) else None

        # Rule-based decision logic
        if current_rsi is not None and current_rsi < 35:
            action = "BUY"
            reason = f"RSI is oversold at {current_rsi}."
        elif current_rsi is not None and current_rsi > 70:
            action = "SELL"
            reason = f"RSI is overbought at {current_rsi}."
        else:
            action = "HOLD"
            reason = f"RSI is neutral at {current_rsi}."

        signal_payload = {
            "price": current_price,
            "rsi": current_rsi,
            "sma_20": current_sma,
            "action": action,
            "reason": reason
        }

        return signal_payload

# --- Test the Strategy ---
if __name__ == "__main__":
    from market_data import MarketData

    # Fetch 6 months of data so we have enough rows for 20-day SMA and 14-day RSI
    feed = MarketData("RELIANCE.NS")
    raw_data = feed.fetch_historical_data(period="6mo", interval="1d")

    strategy = TechnicalStrategy(raw_data)
    result = strategy.evaluate_signal()

    print("\n--- Strategy Output ---")
    for key, value in result.items():
        print(f"{key.capitalize()}: {value}")