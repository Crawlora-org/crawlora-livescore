# LiveScore API endpoint reference and client usage

This reference lists all 16 public LiveScore API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/livescore`, `crawlora-livescore`, and `crawlora-livescore` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape LiveScore locally; Crawlora is independent from and not endorsed by LiveScore or its owners.

The package tracks the public API contract revision `sha256:dd5efaf2982ab983a3696c1398cd9ac95737d0139ea3b76ad1ba681baaa7843f` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `livescore`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `competition` | `competition` | `livescore.competition` | `GET /livescore/competition` | `path` (query, required) | LiveScore competition page and section data |
| `competitions` | `competitions` | `livescore.competitions` | `GET /livescore/competitions` | — | LiveScore competition page directory |
| `liveScores` | `live_scores` | `livescore.live_scores` | `GET /livescore/live-scores` | `sport` (query, required; values: `soccer`, `hockey`, `basketball`, `tennis`, `cricket`), `timezone_offset` (query, optional), `paging` (query, optional), `cursor` (query, optional), `direction` (query, optional; values: `down`, `up`) | LiveScore live scores by sport |
| `match` | `match` | `livescore.match_` | `GET /livescore/match` | `path` (query, required) | LiveScore match details |
| `matchStats` | `match_stats` | `livescore.match_stats` | `GET /livescore/match-stats` | `path` (query, required) | LiveScore match statistics |
| `news` | `news` | `livescore.news` | `GET /livescore/news` | `category` (query, required) | LiveScore news by category or topic |
| `newsArticle` | `news_article` | `livescore.news_article` | `GET /livescore/news-article` | `path` (query, required) | LiveScore news article |
| `newsCategories` | `news_categories` | `livescore.news_categories` | `GET /livescore/news-categories` | — | LiveScore news categories |
| `newsFeed` | `news_feed` | `livescore.news_feed` | `GET /livescore/news-feed` | `include_content` (query, optional) | LiveScore global RSS news feed |
| `newsPublishers` | `news_publishers` | `livescore.news_publishers` | `GET /livescore/news-publishers` | — | LiveScore news publisher directory |
| `player` | `player` | `livescore.player` | `GET /livescore/player` | `path` (query, required) | LiveScore player profile |
| `scores` | `scores` | `livescore.scores` | `GET /livescore/scores` | `sport` (query, required; values: `soccer`, `hockey`, `basketball`, `tennis`, `cricket`), `date` (query, required), `timezone_offset` (query, optional), `paging` (query, optional), `cursor` (query, optional), `direction` (query, optional; values: `down`, `up`) | LiveScore scores and fixtures by sport and date |
| `scoresToc` | `scores_toc` | `livescore.scores_toc` | `GET /livescore/scores-toc` | `sport` (query, required; values: `soccer`, `hockey`, `basketball`, `tennis`, `cricket`), `date` (query, required), `timezone_offset` (query, optional) | LiveScore score date table of contents |
| `search` | `search` | `livescore.search` | `GET /livescore/search` | `sport` (query, required; values: `soccer`, `hockey`, `basketball`, `tennis`, `cricket`), `query` (query, optional), `limit` (query, optional) | Search LiveScore teams, competitions, and regions |
| `sports` | `sports` | `livescore.sports` | `GET /livescore/sports` | — | LiveScore supported sports |
| `team` | `team` | `livescore.team` | `GET /livescore/team` | `path` (query, required) | LiveScore team page and section data |

## Client forms

- JavaScript: import `LiveScoreClient` (also exported as `Client`) from `@crawlora-org/livescore`; use `new LiveScoreClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `LiveScoreClient` (also exported as `Client`) from `crawlora_livescore`; use `with LiveScoreClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncLiveScoreClient`, used with `async with` and `await`.
- Rust: add `crawlora-livescore` with Cargo; import `Client` and the generated operation parameter struct, then call `client.livescore.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-livescore/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
