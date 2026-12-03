import pandas as pd 

from bs4 import BeautifulSoup
import requests
from sympy import false

url = 'https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
}

page = requests.get(url, headers=headers)
print("Status Code:", page.status_code)  # Should print 200

soup = BeautifulSoup(page.text, 'html.parser')

# Note: 'jquery-tablesorter' is injected by JS in the browser, so match 'wikitable sortable'
table = soup.find_all('table')[0]

world_title = table.find_all('th')

world_table_title = [ title.text.strip() for title in world_title ]


df = pd.DataFrame(columns= world_table_title)


column_data = table.find_all('tr')

for row in column_data[1:] : 
    row_data = row.find_all('td')
    indivisual_row_data = [ title.text.strip() for title in row_data ]
    
    length = len(df)    
    result = df.loc[length] = indivisual_row_data
    
    
# writing a csv file for it
result = df.to_csv(r'C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\Webscraping\companies.csv', index=false)

# print(result)