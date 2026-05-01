# import pandas as pd
#
# url = "https://en.wikipedia.org/wiki/NIFTY_50"
# tables = pd.read_html(url)
# nifty50 = tables[1]
# symbols = nifty50['Symbol'].tolist()
# nifty50_symbols = [symbol + ".NS" for symbol in symbols]
# #
# # print(nifty50_symbols)
#
#
# import yfinance as yf
#
# data = yf.download(
#     tickers=nifty50_symbols,
#     period="2y",
#     interval="1d",
#     group_by="ticker",
#     threads=True
# )
#
# print(data.head())


# import sys
# print(sys.executable)
#
# import lxml
# print(lxml.__version__)


# from nsepython import nsefetch
# import pandas as pd
#
# url = "https://www.nseindia.com/api/equity-stockIndices?index=NIFTY%2050"
# data = nsefetch(url)
#
# stocks = pd.DataFrame(data['data'])[["symbol", "open", "dayHigh", "dayLow", "lastPrice"]]
# print(stocks)



# from nsepython import nsefetch
# import pandas as pd
#
# url = "https://www.nseindia.com/api/equity-stockIndices?index=NIFTY%2050"
# data = nsefetch(url)
# stocks = pd.DataFrame(data['data'])[['symbol', 'open', 'dayHigh', 'dayLow', 'lastPrice']]
# print(stocks)




from nsepython import nsefetch
import pandas as pd
import yfinance as yf

url = "https://www.nseindia.com/api/equity-stockIndices?index=NIFTY%2050"
data = nsefetch(url)
stocks = pd.DataFrame(data['data'])[['symbol', 'open', 'lastPrice', 'dayHigh', 'dayLow']]
print(stocks)

stockName = yf.download("ETERNAL.NS", period = "1M")
print(stockName)














































