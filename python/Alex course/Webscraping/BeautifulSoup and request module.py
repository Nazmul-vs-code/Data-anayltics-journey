from bs4 import BeautifulSoup
import requests

url = 'https://www.scrapethissite.com/pages/forms/'

res = requests.get(url)

page = BeautifulSoup(res.text , 'html')

print(page.prettify())