"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class BooksyClient(CrawloraClient):
    """Synchronous Booksy API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-booksy-python/0.1.0')
        super().__init__(*args, **kwargs)

    def business(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('booksy-business', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_review_photos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('booksy-business-review-photos', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('booksy-business-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def businesses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('booksy-businesses', params, response_type=response_type, timeout=timeout, headers=headers)

    def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('booksy-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def treatment_hints(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('booksy-treatment-hints', params, response_type=response_type, timeout=timeout, headers=headers)

    def treatments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('booksy-treatments', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncBooksyClient(AsyncCrawloraClient):
    """Asynchronous Booksy API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-booksy-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def business(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('booksy-business', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_review_photos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('booksy-business-review-photos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('booksy-business-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def businesses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('booksy-businesses', params, response_type=response_type, timeout=timeout, headers=headers)

    async def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('booksy-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def treatment_hints(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('booksy-treatment-hints', params, response_type=response_type, timeout=timeout, headers=headers)

    async def treatments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('booksy-treatments', params, response_type=response_type, timeout=timeout, headers=headers)
