import yfinance as yf

# Lets get the latest data on apple
ticker = yf.Ticker("AAPL")
data = ticker.history(period="1d")
print(data)