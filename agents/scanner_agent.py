
import requests
from bs4 import BeautifulSoup


def fetch_market_page():
    """
    Fetch the official gold and silver market page.
    """

    url = "https://fenegosida.org/"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    return response.text


if __name__ == "__main__":
    html = fetch_market_page()

    print("Website fetched successfully!")
    print(html[:1000])