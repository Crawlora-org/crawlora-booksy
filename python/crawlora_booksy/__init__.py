"""Typed Booksy client for the Crawlora hosted API."""

from .platform import BooksyClient, AsyncBooksyClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = BooksyClient
AsyncClient = AsyncBooksyClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Booksy'
PLATFORM = 'booksy'
CONTRACT_REVISION = 'sha256:1bd4a5a5016d82f4e03982650091822d9fd32cb21ffb925df507fba88b609922'

__all__ = [
    "BooksyClient", "AsyncBooksyClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
