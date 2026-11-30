"""Typed Booksy client for the Crawlora hosted API."""

from .platform import BooksyClient, AsyncBooksyClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = BooksyClient
AsyncClient = AsyncBooksyClient
__version__ = '0.3.0'
DISPLAY_NAME = 'Booksy'
PLATFORM = 'booksy'
CONTRACT_REVISION = 'sha256:6be4ddb853d9245a10aa80f1704fffd5b783360530811d596920b98516d9cf4c'

__all__ = [
    "BooksyClient", "AsyncBooksyClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
