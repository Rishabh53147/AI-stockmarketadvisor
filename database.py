import sqlite3
from datetime import datetime

class TradingDatabase:
    def __init__(self, db_name="trading_system.db"):
        self.db_name = db_name
        self._create_table()

    def _create_table(self):
        """
        Creates the table for storing trade signals if it doesn't already exist.
        """
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS trade_signals (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticker TEXT,
                    price REAL,
                    rsi REAL,
                    sma_20 REAL,
                    action TEXT,
                    reason TEXT,
                    ai_explanation TEXT,
                    timestamp TEXT
                )
            """)
            conn.commit()

    def log_signal(self, ticker: str, signal_data: dict):
        """
        Saves a generated trade signal and AI explanation to the database.
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            # 8 columns to insert (id is autoincrement), exactly 8 placeholders (?)
            cursor.execute("""
                INSERT INTO trade_signals (
                    ticker, price, rsi, sma_20, action, reason, ai_explanation, timestamp
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                ticker,
                signal_data.get("price"),
                signal_data.get("rsi"),
                signal_data.get("sma_20"),
                signal_data.get("action"),
                signal_data.get("reason"),
                signal_data.get("ai_explanation"),
                timestamp
            ))
            conn.commit()
            print(f"[{timestamp}] Successfully logged {signal_data.get('action')} signal for {ticker} to database.")