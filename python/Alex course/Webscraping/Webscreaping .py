from bs4 import BeautifulSoup
import requests

url = 'https://tiiny.host/test-html/'

res = requests.get(url)

page = BeautifulSoup(res.text , 'html')

print(page.prettify())