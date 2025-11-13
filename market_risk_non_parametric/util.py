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

def calculate_returns(values):
    returns = []
    values = values.sort_index().reset_index(drop=True)
    for i in range(0, len(values) - 1):  # Stop one element before the end
        returns.append((values.loc[i] - values.loc[i+1]) / values.loc[i+1] * 100)
    return returns

def calculate_scenarios(returns, values_as_of_date):
    return returns * values_as_of_date
    