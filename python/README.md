# crawlora-booksy — Booksy API client for Python

Python client for Crawlora's hosted Booksy API. It exposes 7 API endpoints covering public business search, categories, services, and reviews. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-python-homepage); the package does not run a browser or scrape
Booksy locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Booksy or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-python-pricing)

## Install

```sh
python -m pip install crawlora-booksy
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_booksy import BooksyClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with BooksyClient(api_key=api_key) as client:
    result_1 = client.categories(country='us')
    print(result_1)
    result_2 = client.businesses(query='barber', country='us', page_size=10)
    print(result_2)
```

The package also exports `Client` as an alias for `BooksyClient`. Operation
methods are available directly in snake_case and through the `booksy`
group. The async package client is `AsyncBooksyClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-booksy/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-booksy/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_booksy import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.categories(country='us')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-booksy/blob/main/examples/python.py) for a complete usage example.

## Supported Booksy API endpoints

This package exposes every route below through direct snake_case methods and the `booksy` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-booksy/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/booksy/business` | `booksy-business` | Get one Booksy business's detail record |
| `GET` | `/booksy/business-review-photos` | `booksy-business-review-photos` | List the customer photos attached to a Booksy business's reviews |
| `GET` | `/booksy/business-reviews` | `booksy-business-reviews` | List one Booksy business's reviews |
| `GET` | `/booksy/businesses` | `booksy-businesses` | List and filter Booksy businesses in one market |
| `GET` | `/booksy/categories` | `booksy-categories` | List Booksy's complete top-level category enum |
| `GET` | `/booksy/treatment-hints` | `booksy-treatment-hints` | Discover Booksy treatment ids for a query |
| `GET` | `/booksy/treatments` | `booksy-treatments` | Discover Booksy treatment ids for one category |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
