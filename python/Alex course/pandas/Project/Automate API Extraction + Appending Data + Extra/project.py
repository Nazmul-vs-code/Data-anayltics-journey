import os
from coinmarketcap import CoinMarketCap

api_key = "31ebdad6b3d442c0b833c698882ed5fd"
if not api_key:
    raise ValueError("Set CMC_PRO_API_KEY before running this script.")

cmc = CoinMarketCap(api_key=api_key)
result = cmc.cryptocurrency.listings_latest(
    start="1",
    limit="10",
    convert="USD",
)
print(result)