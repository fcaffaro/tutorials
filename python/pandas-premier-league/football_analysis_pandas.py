import pandas as pd
import numpy as np
import requests

import re

from clean_tools import clean_df, fuzzy_merge






if __name__ == '__main__':
    premier_league_table = pd.read_html("https://en.wikipedia.org/wiki/2019%E2%80%9320_Premier_League")[4]
    premier_league_table = clean_df(premier_league_table, set_rows_indexes=0)
    print(premier_league_table.head())

    url = 'https://www.soccerstats.com/table.asp?league=england_2020&tid=t'
    header = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
  "X-Requested-With": "XMLHttpRequest"}
    r = requests.get(url, headers=header)

    dfs = pd.read_html(r.text)
    df = clean_df(dfs[10], set_cols_names=1, remove_rows=0, remove_cols=range(len(dfs[10].columns)-3,len(dfs[10].columns)), drop_nan='column')
    print(df.head())

    fuzzy_merge(premier_league_table, df, 'Team[ vte ]', 'Home & Away')

    premier_league_table = premier_league_table.merge(df, left_on ='matches', right_on = 'Home & Away')
    premier_league_table = premier_league_table.astype(
        {'Leading': 'float64', 'Level': 'float64', 'Trailing': 'float64'})

    url = 'https://www.transfermarkt.it/premier-league/startseite/wettbewerb/GB1/plus/?saison_id=2019'
    header = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
        "X-Requested-With": "XMLHttpRequest"}
    r = requests.get(url, headers=header)

    dfs = pd.read_html(r.text)
    market_value = dfs[3]
    market_value = clean_df(market_value, remove_cols = ['Società', 'Società.1', 'name.1', 4, 5, 7, 8, 9, 10  ],
                            remove_rows = df.shape[0] -1, set_cols_names = ['Team', 'Market_value'])
    # market_value = clean_df(market_value, set_cols_names=)
    market_value['Stranieri'] = market_value['Stranieri'].apply(lambda x: re.sub(" mld €", 'e+09', x))
    market_value['Stranieri'] = market_value['Stranieri'].apply(lambda x: re.sub(" mln €", 'e+06', x))
    market_value['Stranieri'] = market_value['Stranieri'].apply(lambda x: re.sub(",", '.', x))

