# import yfinance as yf
#
# # Download last 1 year of data for Cyient DLM (replace with ticker)
# data = yf.download("TATAPOWER.NS", period="1mo")
#
# # must be one of: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, ytd, max
#
# print(data.head())

import yfinance as yf
import pandas as pd

# 1. Define the list of Indian stocks (example list)
# You can replace this with a full list of Nifty 50 or Nifty 500 tickers
tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS", "SBIN.NS"]


def check_ema_crossover(ticker):
    try:
        # Download historical data (at least 200 days for calculation)
        data = yf.download(ticker, period="1y", interval="1d", progress=False)

        if len(data) < 200:
            return None

        # Calculate EMAs
        data['EMA50'] = data['Close'].ewm(span=50, adjust=False).mean()
        data['EMA200'] = data['Close'].ewm(span=200, adjust=False).mean()

        # Get values for the last two days
        today_50 = data['EMA50'].iloc[-1]
        today_200 = data['EMA200'].iloc[-1]
        yesterday_50 = data['EMA50'].iloc[-2]
        yesterday_200 = data['EMA200'].iloc[-2]

        # Check for Golden Cross (50 crossing ABOVE 200)
        if yesterday_50 <= yesterday_200 and today_50 > today_200:
            return "Golden Cross"

        # Check for Death Cross (50 crossing BELOW 200)
        elif yesterday_50 >= yesterday_200 and today_50 < today_200:
            return "Death Cross"

        return None

    except Exception as e:
        print(f"Error processing {ticker}: {e}")
        return None


# 3. Run the filter
print("Scanning for Crossovers...")
for ticker in tickers:
    signal = check_ema_crossover(ticker)
    if signal:
        print(f"[{signal}] found in: {ticker}")