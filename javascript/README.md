# @crawlora-org/livescore — LiveScore API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted LiveScore API.
It exposes 16 API endpoints for live and dated scores, match statistics, competitions, teams, players, search, and news through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-javascript-homepage). It does not run a browser or scrape LiveScore locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by LiveScore or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-javascript-pricing)

## Install

```sh
npm install @crawlora-org/livescore
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { LiveScoreClient } from "@crawlora-org/livescore";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LiveScoreClient({ apiKey });
const result1 = await client.sports({});
console.log(result1);
const result2 = await client.liveScores({ sport: "football" });
console.log(result2);
```

The client also exports `Client` as an alias for `LiveScoreClient`. Operation
methods are available directly in camelCase and through the `livescore`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-livescore/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-livescore/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported LiveScore API endpoints

This package exposes each route below as a direct method and through the `livescore` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-livescore/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
