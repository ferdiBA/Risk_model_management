import pandas as pd
import yfinance as yf
import math
from datetime import datetime, timedelta
import numpy as np

def get_market_data(tickers, fx_ticker, as_of, n_obs):

    buffer_years = math.ceil(n_obs / 365) + 1

    end = pd.to_datetime(as_of) + timedelta(days=1)
    start = pd.to_datetime(as_of) - pd.DateOffset(years = buffer_years)

    equity = yf.download(tickers, start=start, end=end)["Close"]
    exchange = yf.download(fx_ticker, start=start, end=end)["Close"]


    if equity.empty:
        raise ValueError("No prices downloaded.")
    elif exchange.empty:
        raise ValueError("No exchange rate downloaded.")

    return equity, exchange

def calculate_returns(equity_prices, fx_prices, n_obs):

    prices_all = equity_prices.join(fx_prices, how = "inner")
    returns_all = prices_all.pct_change().dropna().tail(n_obs)
    
    fx_name = fx_prices.columns[0]
    equity_cols = equity_prices.columns

    R_eq = returns_all[equity_cols]
    R_fx = returns_all[fx_name]

    R_total = (1 + R_eq).mul(1 + R_fx, axis=0) - 1

    return R_eq, R_fx, R_total

def calculate_var(loss, alpha):
    var = np.quantile(loss, alpha)
    
    return var

def calculate_es(loss, alpha):
    loss = np.asarray(loss)
    loss_sorted = np.sort(loss)

    n = len(loss_sorted)
    idx = int(np.ceil(alpha * n))
    
    tail = loss_sorted[idx:]

    return tail.mean()