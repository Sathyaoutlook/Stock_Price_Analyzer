import yfinance as yf
import matplotlib.pyplot as plt

def fetch_and_plot(symbol):
    try:
        stock = yf.Ticker(symbol)
        hist = stock.history(period="6mo")
        print(hist.describe())

        hist['Close'].plot(title=f"{symbol} Closing Prices")
        plt.xlabel("Date")
        plt.ylabel("Price")
        plt.grid()
        plt.show()
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    ticker = input("Enter stock symbol (e.g., AAPL): ").strip()
    fetch_and_plot(ticker)