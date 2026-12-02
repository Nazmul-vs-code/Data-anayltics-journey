from bs4 import BeautifulSoup
import requests

url = 'https://www.scrapethissite.com/pages/forms/'

res = requests.get(url)

soup = BeautifulSoup(res.text, 'html')

div = soup.findAll('div') # Finds all the divs from that page of the url

print(div)