# Crawlora LiveScore API client for Ruby (`crawlora-livescore`)

This Ruby gem calls Crawlora's hosted LiveScore API at `https://api.crawlora.net/api/v1`. It exposes 16 endpoints covering live and dated scores, match statistics, competitions, teams, players, search, and news; it does not call or scrape LiveScore directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-ruby-pricing)

## Install

```ruby
gem "crawlora-livescore"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/livescore"

client = Crawlora::Livescore::Client.new
result = client.request("livescore-search", JSON.parse("{\"sport\": \"soccer\", \"query\": \"sample\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 16 API operations.

```ruby
client = Crawlora::Livescore::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported LiveScore API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-livescore/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-livescore) for account setup, the API operation reference, and release history.
