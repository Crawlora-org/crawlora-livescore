# Crawlora LiveScore API client for Java

The official Java client for Crawlora's hosted LiveScore API. It exposes 16 endpoints covering live and dated scores, match statistics, competitions, teams, players, search, and news. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-livescore</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-java-console) to get an API key.

```java
import net.crawlora.livescore.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.competition(Map.ofEntries(Map.entry("path", "sample")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported LiveScore API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-livescore/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-livescore)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-java-api-docs)
