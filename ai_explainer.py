from langchain_ollama import ChatOllama

class AIExplainer:
    def __init__(self, model_name="llama3.2", temperature=0.3):
        """
        Initializes the local Ollama LLM instance.
        """
        self.llm = ChatOllama(model=model_name, temperature=temperature)

    def generate_explanation(self, ticker: str, signal_data: dict) -> str:
        """
        Takes the signal dictionary and produces a plain-English explanation.
        """
        price = signal_data.get("price")
        rsi = signal_data.get("rsi")
        sma_20 = signal_data.get("sma_20")
        action = signal_data.get("action")
        reason = signal_data.get("reason")

        prompt = f"""
You are an expert financial analyst. 

Stock: {ticker}
Current Price: ₹{price}
14-Day RSI: {rsi}
20-Day SMA: ₹{sma_20}
Algorithm Decision: {action} ({reason})

Write a concise, 1-to-2 sentence explanation of why the algorithm made this decision and what it means for a retail investor. 
Do not include technical jargon without briefly defining it.
"""
        try:
            print(f"Generating AI rationale for {ticker} using {self.llm.model}...")
            response = self.llm.invoke(prompt)
            return response.content.strip()
        except Exception as e:
            print(f"Error generating AI explanation: {e}")
            return f"Trade signal generated for {ticker}: {action} at ₹{price} based on {reason}."

# --- Test the AI Explainer ---
if __name__ == "__main__":
    explainer = AIExplainer()

    # Mock signal dictionary matching strategy.py output
    mock_signal = {
        "price": 1302.4,
        "rsi": 58.52,
        "sma_20": 1311.2,
        "action": "HOLD",
        "reason": "RSI is neutral at 58.52."
    }

    explanation = explainer.generate_explanation("RELIANCE.NS", mock_signal)
    
    print("\n--- AI Output ---")
    print(explanation)