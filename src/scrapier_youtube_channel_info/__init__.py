"""Official Python client for the Scrapier ``youtube-channel-info`` endpoint.

Scrape a YouTube channel's about page, stats and recent tabs in one
call.

Reads a channel's whole public surface in one request: the about page,
the subscriber and view statistics, and the recent items from its
videos, shorts, live and community tabs.

One call instead of five. For a deep walk of any single tab, use the
dedicated endpoint -- this returns the recent slice of each.

::

    from scrapier_youtube_channel_info import YoutubeChannelInfo

    client = YoutubeChannelInfo(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    channel = client.channel_info("MrBeast")[0]
    print(channel["stats"])        # subscribers live in here
    print(channel["about"])        # description and links
    print(len(channel["videos"]), "recent videos")

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncYoutubeChannelInfo` is the same surface, awaited.

One package per endpoint: this one wraps ``youtube-channel-info`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncYoutubeChannelInfo
from .client import YoutubeChannelInfo
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "YoutubeChannelInfo",
    "AsyncYoutubeChannelInfo",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
]
