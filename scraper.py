import requests
from bs4 import BeautifulSoup
import csv

url = 'http://quotes.toscrape.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

quotes = []
for quote in soup.find_all('div', class_='quote'):
    text = quote.find('span', class_='text').text
    author = quote.find('small', class_='author').text
    quotes.append({'quote': text, 'author': author})

with open('quotes.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['quote', 'author'])
    writer.writeheader()
    writer.writerows(quotes)

print("Scraped quotes saved to quotes.csv")