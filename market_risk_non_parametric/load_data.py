import yfinance as yf
import pandas as pd

def load_market_values(tickers, period):
    all_price_series = []
    for i in tickers:
        dat = yf.Ticker(i)
        price = dat.history(period=period)['Close'] # fetch closing price
        price = pd.Series(price).rename(i)
        all_price_series.append(price)
    
    df = pd.concat(all_price_series, axis=1)
    return df

