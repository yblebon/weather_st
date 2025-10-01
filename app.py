import streamlit as st
from bs4 import BeautifulSoup
import requests
import re


def getHTMLdocument(url):
    response = requests.get(url)
    return response.text

def parseHtml(html):
    soup = BeautifulSoup(html, 'html.parser')
    return soup

def extract_data(soup):
    data = {}

    # headers
    for m in soup.find_all('meta'):
      try:
        k = m.attrs['name']
        data[k] = None
      except KeyError:
        pass

      try:
        c = m.attrs['content']
        data[k] = c
      except KeyError:
        pass

    # details
    details = soup.find_all(attrs={"id": "todayDetails"})
    # print(details)

    v = details.find_all(attrs={"data-testid":"TemperatureValue"})
    print(v)
    return data


def main():
    url = "https://weather.com/weather/today/l/310872dc904e3b91cfd9fcf8a4aadfab825dda08f5d1b5326ad0dc05817b74f8"
    html = getHTMLdocument(url)
    soup = parseHtml(html)
    data = extract_data(soup)
    print(data)


if __name__ == "__main__":
     main()

