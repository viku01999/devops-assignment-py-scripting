import requests
from bs4 import BeautifulSoup

# Website
url = "https://quotes.toscrape.com/"

# GET
response = requests.get(url)

# status
if response.status_code == 200:
    print("Website accessed successfully!\n")

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract quotes
    quotes = soup.find_all("span", class_="text")

    print("Extracted Quotes:\n")

    for i, quote in enumerate(quotes, start=1):
        print(f"{i}. {quote.text}")

else:
    print("Failed to access website.")