# Changelog

All notable changes to `scrapier-youtube-channel-info` are recorded
here. This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `youtube-channel-info` endpoint.

### Added

- `YoutubeChannelInfo` and `AsyncYoutubeChannelInfo`, with identical surfaces.
- `channel_info` and `channel_info_page`.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-youtube-channel-info` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `channel` for the wire's `urls`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **Everything is nested, and nothing is flat.** There is no
``subscribers`` or ``title`` at the top level -- they are inside
``stats`` and ``about`` respectively. The row is six blocks and three
scalars, which is what makes it one call rather than five.

- **It does not paginate.** Measured live: ``next_cursor`` comes back
``None`` and one row arrives per channel, so there is no ``iter_``
method here. The tabs carry a recent slice, not the whole history.

- **For a full tab, use the dedicated endpoint.**
``scrapier-youtube-channel-video-scraper`` walks every video,
``scrapier-youtube-channel-live`` every stream, and
``scrapier-youtube-community-posts`` every post. This endpoint's tabs
are a preview.

- Field names are camelCase here (``channelUrl``, ``scrapedAt``) while
most other YouTube endpoints in this family are snake_case.

[0.1.0]: https://github.com/devscraper-007/scrapier-youtube-channel-info/releases/tag/v0.1.0
