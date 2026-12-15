# LiveScore clients for Crawlora

Official Crawlora client packages for the hosted LiveScore API. Access 16 API endpoints covering live and dated scores, match statistics, competitions, teams, players, search, and news from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape LiveScore locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by LiveScore or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/livescore`](javascript/README.md)
- Python: [`crawlora-livescore`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-livescore`](go.mod)
- Ruby: [`crawlora-livescore`](ruby/README.md)
- Java: [`net.crawlora:crawlora-livescore:0.1.0`](java/README.md)
- PHP: [`crawlora/livescore`](php/README.md)
- Rust: [`crawlora-livescore`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 16 selected public LiveScore API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/livescore/competition` | `livescore-competition` | LiveScore competition page and section data |
| `GET` | `/livescore/competitions` | `livescore-competitions` | LiveScore competition page directory |
| `GET` | `/livescore/live-scores` | `livescore-live-scores` | LiveScore live scores by sport |
| `GET` | `/livescore/match` | `livescore-match` | LiveScore match details |
| `GET` | `/livescore/match-stats` | `livescore-match-stats` | LiveScore match statistics |
| `GET` | `/livescore/news` | `livescore-news` | LiveScore news by category or topic |
| `GET` | `/livescore/news-article` | `livescore-news-article` | LiveScore news article |
| `GET` | `/livescore/news-categories` | `livescore-news-categories` | LiveScore news categories |
| `GET` | `/livescore/news-feed` | `livescore-news-feed` | LiveScore global RSS news feed |
| `GET` | `/livescore/news-publishers` | `livescore-news-publishers` | LiveScore news publisher directory |
| `GET` | `/livescore/player` | `livescore-player` | LiveScore player profile |
| `GET` | `/livescore/scores` | `livescore-scores` | LiveScore scores and fixtures by sport and date |
| `GET` | `/livescore/scores-toc` | `livescore-scores-toc` | LiveScore score date table of contents |
| `GET` | `/livescore/search` | `livescore-search` | Search LiveScore teams, competitions, and regions |
| `GET` | `/livescore/sports` | `livescore-sports` | LiveScore supported sports |
| `GET` | `/livescore/team` | `livescore-team` | LiveScore team page and section data |

## License

MIT. See [LICENSE](LICENSE).
