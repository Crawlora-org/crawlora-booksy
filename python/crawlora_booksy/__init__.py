"""Typed Booksy client for the Crawlora hosted API."""

from .platform import BooksyClient, AsyncBooksyClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = BooksyClient
AsyncClient = AsyncBooksyClient
__version__ = '0.2.0'
DISPLAY_NAME = 'Booksy'
PLATFORM = 'booksy'
CONTRACT_REVISION = 'sha256:8a694c31d400d371e9d22b5cb3c44a595e21ec970881d93f6b5cd23f57392c83'

__all__ = [
    "BooksyClient", "AsyncBooksyClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
