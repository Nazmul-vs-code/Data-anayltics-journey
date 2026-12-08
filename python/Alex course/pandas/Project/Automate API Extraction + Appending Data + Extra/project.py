from genericpath import isfile

import pandas as pd 
from requests import Request, Session
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects
import json
from coinmarketcap import CoinMarketCap
import os
from time import time
from time import sleep
import seaborn as sns
import matplotlib.pyplot as plt

pd.set_option('display.float_format', lambda x : '%.5f' % x)

# The api calling function which pulls crypto currencey letest market data

df = pd.DataFrame()

def api_runner () :
    global df
    api_key = "31ebdad6b3d442c0b833c698882ed5fd"
    if not api_key:
        raise ValueError("Set CMC_PRO_API_KEY before running this script.")

    cmc = CoinMarketCap(api_key=api_key)
    data = cmc.cryptocurrency.listings_latest(
        start="1",
        limit="15",
        convert="USD",
    )

    data = data.to_dict()

    df2 = pd.json_normalize(data['data'])

    df2['Timestamp'] = pd.to_datetime('now')
    df = pd.concat([df, df2], ignore_index=True)
    
    filePath = r'C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\Project\Automate API Extraction + Appending Data + Extra\API.csv'
    
    if os.path.isfile(filePath) :
        df.to_csv(filePath, header='column_names')
    else : 
        df.to_csv(filePath, mode='a',header=False)


    
    
# for i in range(5):
#     api_runner()
#     print('Api runner completed')
#     sleep(2)
    

# exit()

# api_runner()

df3 = pd.read_csv(r'C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\Project\Automate API Extraction + Appending Data + Extra\API.csv')

# print(df3.info())

#----------> grouping based on times

quote_df = pd.json_normalize(df3['quote'].apply(eval).str[0]).add_prefix('quote.USD.')
df3 = df3.join(quote_df)

df4 = df3.groupby('name', sort=False)[[
    'quote.USD.percent_change_1h',
    'quote.USD.percent_change_24h',
    'quote.USD.percent_change_7d',
    'quote.USD.percent_change_30d',
    'quote.USD.percent_change_60d',
    'quote.USD.percent_change_90d'
]].mean()


# 1. Pivot the 6 time-change columns into rows (MultiIndex: name + time interval)
df5 = df4.stack()

# 2. Convert the stacked Series back into a DataFrame with a 'values' column
df6 = df5.to_frame(name='values')

df6 = df6.reset_index()

df6.rename(columns={"level_1" : "Percent_change"}, inplace=True)

# Formate the percentage hours
df6['Percent_change'] = df6['Percent_change'].str.replace('quote.USD.percent_change_', '', regex=True)

# print(df6, ' \n -------------------------')
# print(df3)


# --------------> Visualize MarketPlace coin's data 

# sns.catplot(x='Percent_change', y='values', hue='name', data=df6, kind='point')
# plt.show()


# --------------> Bit coin survey

df7 = df3[['name', 'quote.USD.price','Timestamp']]
bitCoinData = df7.query("name == 'Bitcoin'")

#visualize bitcoinData
sns.catplot(y='quote.USD.price', x='Timestamp', data=bitCoinData, kind='point', hue='name')
plt.show()

# print(bitCoinData)




# ---------------------------------------------- > WOrks

# 'updated :
# >> - normal data cleaning
# >> - adding timstamp
# >> - saving into csv from api calles of cryptodata
# >> - grouping for minimal cyrpto data test based on crypto currency name
# >> - then again etting data from that saved CSV
# >> - Visualizing cyrto data based on grouping
# >> - Visualizing bitcoin from few minutes global bitcoin"s survey data '
