import pandas as pd 
from requests import Request, Session
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects
import json
from coinmarketcap import CoinMarketCap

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

df = pd.json_normalize(data['data'])

df['Timestamp'] = pd.to_datetime('now')


print(df)