# Crawlora LiveScore API client for PHP (`crawlora/livescore`)

This PHP package calls Crawlora's hosted LiveScore API at `https://api.crawlora.net/api/v1`. It exposes 16 endpoints covering live and dated scores, match statistics, competitions, teams, players, search, and news. It does not call or scrape LiveScore directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-php-pricing)

## Install

```sh
composer require crawlora/livescore
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Livescore\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("livescore-search", ['sport' => 'soccer', 'query' => 'sample']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 16 API operations.

## Supported LiveScore API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-livescore/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-livescore). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-livescore/blob/main/docs/usage.md).
