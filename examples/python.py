import os

from crawlora_booksy import BooksyClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with BooksyClient(api_key=api_key) as client:
    categories = client.categories(country='us')
    print('categories', categories)
    businesses = client.businesses(query='barber', country='us', page_size=10)
    print('businesses', businesses)
