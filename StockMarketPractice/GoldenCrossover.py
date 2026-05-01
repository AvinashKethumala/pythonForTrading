import yfinance as yf
import pandas as pd
import warnings

# Ignore those specific yfinance warnings
warnings.simplefilter(action='ignore', category=FutureWarning)

# Expanded list of Indian tickers
tickers = [
    "RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS",
    "SBIN.NS", "ADANIENT.NS", "BHARTIARTL.NS", "WIPRO.NS"
]


def check_ema_crossover(ticker, lookback_days=5):
    try:
        # Added auto_adjust=True to fix the warning
        data = yf.download(ticker, period="1y", interval="1d", progress=False, auto_adjust=True)

        if len(data) < 201:
            return None

        # Calculate EMAs
        data['EMA50'] = data['Close'].ewm(span=50, adjust=False).mean()
        data['EMA200'] = data['Close'].ewm(span=200, adjust=False).mean()

        # Check the last 'X' days for a crossover
        for i in range(1, lookback_days + 1):
            idx = -i
            today_50 = data['EMA50'].iloc[idx]
            today_200 = data['EMA200'].iloc[idx]
            yesterday_50 = data['EMA50'].iloc[idx - 1]
            yesterday_200 = data['EMA200'].iloc[idx - 1]

            if yesterday_50 <= yesterday_200 and today_50 > today_200:
                # Return the date it happened
                date_str = data.index[idx].strftime('%Y-%m-%d')
                return f"Golden Cross on {date_str}"

        return None

    except Exception as e:
        return None


print("--- Scanning Indian Markets for EMA 50/200 Crossovers (Last 5 Days) ---")
found = False
for ticker in tickers:
    signal = check_ema_crossover(ticker)
    if signal:
        print(f"✅ {ticker}: {signal}")
        found = True

if not found:
    print("No crossovers found in the selected tickers within the lookback period.")