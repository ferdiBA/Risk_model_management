import yfinance as yf
import pandas as pd
from load_data import load_market_values

tickers = ['MSFT', 'NVDA', 'AAPL', 'AMZN', 'META']
period = '2y'

df = load_market_values(tickers, '1mo')
print(df.head())

quantities = [10000, 15000, 8000, 5000, 9000]

