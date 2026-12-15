"""Typed LiveScore client for the Crawlora hosted API."""

from .platform import LiveScoreClient, AsyncLiveScoreClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LiveScoreClient
AsyncClient = AsyncLiveScoreClient
__version__ = '0.1.0'
DISPLAY_NAME = 'LiveScore'
PLATFORM = 'livescore'
CONTRACT_REVISION = 'sha256:dd5efaf2982ab983a3696c1398cd9ac95737d0139ea3b76ad1ba681baaa7843f'

__all__ = [
    "LiveScoreClient", "AsyncLiveScoreClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
