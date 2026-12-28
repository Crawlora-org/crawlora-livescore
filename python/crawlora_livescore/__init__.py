"""Typed LiveScore client for the Crawlora hosted API."""

from .platform import LiveScoreClient, AsyncLiveScoreClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LiveScoreClient
AsyncClient = AsyncLiveScoreClient
__version__ = '0.2.0'
DISPLAY_NAME = 'LiveScore'
PLATFORM = 'livescore'
CONTRACT_REVISION = 'sha256:d53aa0a47c764cd20b6bfb8cdba82b9fcf80310f23e96f15c74304b6320f4d25'

__all__ = [
    "LiveScoreClient", "AsyncLiveScoreClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
