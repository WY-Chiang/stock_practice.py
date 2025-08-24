import yfinance as yf
import matplotlib.pyplot as plt

# AAPL = yf.Ticker("AAPL")
# hist = AAPL.history("1mo")
# stock = yf.Ticker("股票代碼")
# historical_data = stock.history(period="1mo", interval="1d", start=None, end=None, actions=True, auto_adjust=True, back_adjust=False)
#

taiwan_2330 = yf.Ticker("2330.TW")
AAPL = yf.Ticker("AAPL")
# data = taiwan_2330.history(period="3mo")
# data_AAPL = AAPL.history(period = "3mo")
data_AAPL = AAPL.history(
    period="10y",
    interval="1mo",
    start="2000-01-01",
    end="2010-01-01",
    actions=True,
    auto_adjust=True,
    back_adjust=False)

# 畫出收盤價圖片
# data['Close'].plot()
data_AAPL['Close'].plot()
print(data_AAPL)
plt.show()