import requests
from bs4 import BeautifulSoup

website = "https://quotes.toscrape.com/page/{}/"

def get_quotes(page_number):
    url = website.format(page_number)

    response = requests.get(url)

    if response.status_code != 200:
        return None, None

    soup = BeautifulSoup(response.text, "html.parser")

    quote_list = soup.find_all("span", class_="text")
    author_list = soup.find_all("small", class_="author")

    return quote_list, author_list