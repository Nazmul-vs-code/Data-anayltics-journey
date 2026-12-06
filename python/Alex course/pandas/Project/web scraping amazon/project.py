from email import header

import pandas as pd 
from bs4 import BeautifulSoup
import requests
import time
import smtplib
import csv
import datetime


# URL = 'https://www.amazon.com/realpeoplegoods-Data-Analyst-Gift-Scientist/dp/B093DPWBY6/ref=sr_1_1?dib=eyJ2IjoiMSJ9.WuxFiDxbRG3G0BEYSZXCa6CS3obiNoxFtilv_HLm0kt_SeX1H1eHjhjY2UAEC5f3xvXI8su4Gx80odfNhyySA5wWfy6WllF49RuWjodNHo4J8JAZct_kr1bGypa0aCw9hpCmFpfRh2J2eAIPCGD1IbMBrb9p2F_3_Q6XIRRzzsjbsIsqZJAn_fltyF2QspIPj7HNUNyOy4rAMpzTgWwVH3Yoz153mVXGVTkWSu3sugBkwFkOAqKv1B-KEX8opnpV4v8h8mAJLb09BHVdY1N23vo8SXJKR5VzoOuE0Vu1Skk.WJu_wrAbeTz0_MHVoj9nqtj9Ugz_r5BSubBHbwg0zik&dib_tag=se&keywords=data+analyst+t+shirt&qid=1796542343&sr=8-1'

# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36",
#     "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
#     "Accept-Encoding": "gzip, deflate, br",
#     "Accept-Language": "en-US,en;q=0.9",
#     "Sec-Ch-Ua": '"Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"',
#     "Sec-Ch-Ua-Mobile": "?0",
#     "Sec-Ch-Ua-Platform": '"Windows"',
#     "Sec-Fetch-Dest": "document",
#     "Sec-Fetch-Mode": "navigate",
#     "Sec-Fetch-Site": "none",
#     "Sec-Fetch-User": "?1",
#     "Upgrade-Insecure-Requests": "1",
# }

# page = requests.get(URL, headers=headers)

# # ---------> 1. Get basic data from scraper
# soup1 = BeautifulSoup(page.content, 'html.parser')
# soup2 = BeautifulSoup(soup1.prettify(), 'html.parser')

# title = soup1.find(id='productTitle').get_text().strip()
# price = soup1.find(id='apex-pricetopay-accessibility-label').get_text().strip()[1:]

# # ---------> 2. Saving into the csv
# headers = ['title', 'price', 'date']
# daaa = datetime.date.today()
# data = [title, price, daaa]

# # with open('AmazonWebScraper.csv', 'w', newline='', encoding='UTF8') as f:
# #     writer = csv.writer(f)
# #     writer.writerow(headers)
# #     writer.writerow(data)

# # Get the data from the file
# df = pd.read_csv(r'C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\AmazonWebScraper.csv')

# # ---------> 3. Appending data
# with open('AmazonWebScraper.csv', '+a', newline='', encoding='UTF8') as f:
#     writer = csv.writer(f)
#     # writer.writerow(headers)
#     writer.writerow(data)

# ---------> 4. demo function

def checkPrice () :
    URL = 'https://www.amazon.com/realpeoplegoods-Data-Analyst-Gift-Scientist/dp/B093DPWBY6/ref=sr_1_1?dib=eyJ2IjoiMSJ9.WuxFiDxbRG3G0BEYSZXCa6CS3obiNoxFtilv_HLm0kt_SeX1H1eHjhjY2UAEC5f3xvXI8su4Gx80odfNhyySA5wWfy6WllF49RuWjodNHo4J8JAZct_kr1bGypa0aCw9hpCmFpfRh2J2eAIPCGD1IbMBrb9p2F_3_Q6XIRRzzsjbsIsqZJAn_fltyF2QspIPj7HNUNyOy4rAMpzTgWwVH3Yoz153mVXGVTkWSu3sugBkwFkOAqKv1B-KEX8opnpV4v8h8mAJLb09BHVdY1N23vo8SXJKR5VzoOuE0Vu1Skk.WJu_wrAbeTz0_MHVoj9nqtj9Ugz_r5BSubBHbwg0zik&dib_tag=se&keywords=data+analyst+t+shirt&qid=1796542343&sr=8-1'

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "Accept-Encoding": "gzip, deflate, br",
        "Accept-Language": "en-US,en;q=0.9",
        "Sec-Ch-Ua": '"Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"',
        "Sec-Ch-Ua-Mobile": "?0",
        "Sec-Ch-Ua-Platform": '"Windows"',
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-User": "?1",
        "Upgrade-Insecure-Requests": "1",
    }

    page = requests.get(URL, headers=headers)

    # ---------> 1. Get basic data from scraper
    soup1 = BeautifulSoup(page.content, 'html.parser')
    soup2 = BeautifulSoup(soup1.prettify(), 'html.parser')

    title = soup1.find(id='productTitle').get_text().strip()

    price = soup1.find(id='apex-pricetopay-accessibility-label').get_text().strip()[1:]

    # ---------> 2. Saving into the csv
    headers = ['title', 'price', 'date']
    daaa = datetime.date.today()
    data = [title, price, daaa]

    # Get the data from the file
    df = pd.read_csv(r'C:\Users\Nazmul Huda\OneDrive\Desktop\Data analyst\python\Alex course\pandas\AmazonWebScraper.csv')

    # ---------> 3. Appending data
    with open('AmazonWebScraper.csv', '+a', newline='', encoding='UTF8') as f:
        writer = csv.writer(f)
        writer.writerow(data)

    print(df)


while True : 
    # Check the price, then wait before checking again.
    checkPrice()
    time.sleep(86400)

