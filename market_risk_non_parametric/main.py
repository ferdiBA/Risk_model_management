import pandas as pd
import matplotlib.pyplot as plt
from util import load_market_values
from util import calculate_returns
from util import calculate_scenarios

import datetime
from zoneinfo import ZoneInfo

tickers = ['MSFT', 'NVDA', 'AAPL', 'AMZN', 'META']
quantities = [10000, 15000, 8000, 5000, 9000]
period = '2y'
var_percentage = 99
es_percentage = 97.5
# Using US Eastern Time (most common for US markets)
date = datetime.datetime(year=2025, month=11, day=13, tzinfo=ZoneInfo("America/New_York"))

df = load_market_values(tickers, period)
print(df.head(5))
print(df.info())
values_as_of_date = df.loc[date]
print(values_as_of_date)
portfolio_market_value = sum(quantities * values_as_of_date)
print(f'The market value of the portfolio as of {date}: {portfolio_market_value}')

df_returns = df.apply(calculate_returns, axis=0)

scenarios = calculate_scenarios(df_returns, pd.Series(values_as_of_date))
print(scenarios)
scenarios['MSFT'].sort_values().hist().plot()
plt.show()
plt.close()

# Calculate VAR at 99%
number_obs = scenarios.shape[0]
select_obs = int(round(number_obs * (100 - var_percentage) / 100, 0))
all_99_percentile_obs = []
print(f'Select {select_obs} worst observation.\n')
for i in scenarios.columns:
    all_99_percentile_obs.append(scenarios[i].sort_values().reset_index(drop=True)[select_obs])

print(f'VaR at {var_percentage}: {round(pd.Series(all_99_percentile_obs).sum(), 2)}')