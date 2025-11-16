from datetime import datetime, timedelta
import pandas as pd
from util import get_market_data
from util import calculate_returns
from util import calculate_var
from util import calculate_es

tickers = ["NVDA", "MSFT", "AAPL", "AMZN", "META"]
shares = [10000, 15000, 8000, 5000, 9000]
fx_ticker = "EURUSD=X"
as_of_date = "2025-09-30"
n_obs = 500
alpha_var = 0.99
alpha_es = 0.975

equity_prices, fx_prices = get_market_data(tickers, fx_ticker, as_of_date, n_obs)

R_eq, R_fx, R_total = calculate_returns(equity_prices, fx_prices, n_obs)

current_prices_usd = equity_prices.iloc[-1]  
fx0 = fx_prices.iloc[-1, 0]          

V0_usd = (current_prices_usd * shares).sum()
V0_eur = V0_usd / fx0                         

scen_eq_usd = current_prices_usd * (1 + R_eq) 
scen_fx = fx0 * (1 + R_fx)                     

#Total
V_usd_total = (scen_eq_usd * shares).sum(axis=1)
V_eur_total = V_usd_total / scen_fx             
pnl_total = V_eur_total - V0_eur
loss_total = -pnl_total

#EQUITY
V_usd_eq = (scen_eq_usd * shares).sum(axis=1)
V_eur_eq = V_usd_eq / fx0 
pnl_eq = V_eur_eq - V0_eur
loss_eq = -pnl_eq

#FX
V_eur_fx = V0_usd / scen_fx
pnl_fx = V_eur_fx - V0_eur
loss_fx = -pnl_fx

#VaR
var_total = calculate_var(loss_total, alpha_var)
var_eq = calculate_var(loss_eq, alpha_var)
var_fx = calculate_var(loss_fx, alpha_var)

#ES
es_total = calculate_es(loss_total, alpha_es)
es_eq = calculate_es(loss_eq, alpha_es)
es_fx = calculate_es(loss_fx, alpha_es)

# Create results DataFrame
results_data = {
    'Metric': [
        'Portfolio Value (EUR)',
        f'{alpha_var*100}% VaR TOTAL (EUR)',
        f'{alpha_var*100}% VaR EQUITY (EUR)',
        f'{alpha_var*100}% VaR FX (EUR)',
        f'{alpha_es*100}% ES TOTAL (EUR)',
        f'{alpha_es*100}% ES EQUITY (EUR)',
        f'{alpha_es*100}% ES FX (EUR)'
    ],
    'Value': [
        V0_eur,
        var_total,
        var_eq,
        var_fx,
        es_total,
        es_eq,
        es_fx
    ]
}

results_df = pd.DataFrame(results_data)

# Export to Excel
results_df.to_excel('result.xlsx', index=False, sheet_name='Risk Metrics')

print("Results saved to 'result.xlsx'")
print("\nSummary:")
print("Portfolio value (EUR):", V0_eur)
print()
print(f"{alpha_var*100}% VaR TOTAL  (EUR):", var_total)
print(f"{alpha_var*100}% VaR EQUITY (EUR):", var_eq)
print(f"{alpha_var*100}% VaR FX     (EUR):", var_fx)
print()
print(f"{alpha_es*100}% ES TOTAL  (EUR):", es_total)
print(f"{alpha_es*100}% ES EQUITY (EUR):", es_eq)
print(f"{alpha_es*100}% ES FX     (EUR):", es_fx)