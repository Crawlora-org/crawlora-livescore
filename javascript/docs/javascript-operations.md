# Crawlora LiveScore JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `16`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| livescore | `livescore.competition` | `livescore-competition` | `GET /livescore/competition` | `path` (query string required) | `ApiKeyAuth` | `LivescoreCompetitionResponse` |  |
| livescore | `livescore.competitions` | `livescore-competitions` | `GET /livescore/competitions` | none | `ApiKeyAuth` | `LivescoreCompetitionsResponse` |  |
| livescore | `livescore.liveScores` | `livescore-live-scores` | `GET /livescore/live-scores` | `sport` (query "soccer" \| "hockey" \| "basketball" \| "tennis" \| "cricket" required)<br>`timezone_offset` (query number)<br>`paging` (query boolean)<br>`cursor` (query string)<br>`direction` (query "down" \| "up") | `ApiKeyAuth` | `LivescoreLiveScoresResponse` |  |
| livescore | `livescore.match` | `livescore-match` | `GET /livescore/match` | `path` (query string required) | `ApiKeyAuth` | `LivescoreMatchResponse` |  |
| livescore | `livescore.matchStats` | `livescore-match-stats` | `GET /livescore/match-stats` | `path` (query string required) | `ApiKeyAuth` | `LivescoreMatchStatsResponse` |  |
| livescore | `livescore.news` | `livescore-news` | `GET /livescore/news` | `category` (query string required) | `ApiKeyAuth` | `LivescoreNewsResponse` |  |
| livescore | `livescore.newsArticle` | `livescore-news-article` | `GET /livescore/news-article` | `path` (query string required) | `ApiKeyAuth` | `LivescoreNewsArticleResponse` |  |
| livescore | `livescore.newsCategories` | `livescore-news-categories` | `GET /livescore/news-categories` | none | `ApiKeyAuth` | `LivescoreNewsCategoriesResponse` |  |
| livescore | `livescore.newsFeed` | `livescore-news-feed` | `GET /livescore/news-feed` | `include_content` (query boolean) | `ApiKeyAuth` | `LivescoreNewsFeedResponse` |  |
| livescore | `livescore.newsPublishers` | `livescore-news-publishers` | `GET /livescore/news-publishers` | none | `ApiKeyAuth` | `LivescoreNewsPublishersResponse` |  |
| livescore | `livescore.player` | `livescore-player` | `GET /livescore/player` | `path` (query string required) | `ApiKeyAuth` | `LivescorePlayerResponse` |  |
| livescore | `livescore.scores` | `livescore-scores` | `GET /livescore/scores` | `sport` (query "soccer" \| "hockey" \| "basketball" \| "tennis" \| "cricket" required)<br>`date` (query string required)<br>`timezone_offset` (query number)<br>`paging` (query boolean)<br>`cursor` (query string)<br>`direction` (query "down" \| "up") | `ApiKeyAuth` | `LivescoreScoresResponse` |  |
| livescore | `livescore.scoresToc` | `livescore-scores-toc` | `GET /livescore/scores-toc` | `sport` (query "soccer" \| "hockey" \| "basketball" \| "tennis" \| "cricket" required)<br>`date` (query string required)<br>`timezone_offset` (query number) | `ApiKeyAuth` | `LivescoreScoresTocResponse` |  |
| livescore | `livescore.search` | `livescore-search` | `GET /livescore/search` | `sport` (query "soccer" \| "hockey" \| "basketball" \| "tennis" \| "cricket" required)<br>`query` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `LivescoreSearchResponse` |  |
| livescore | `livescore.sports` | `livescore-sports` | `GET /livescore/sports` | none | `ApiKeyAuth` | `LivescoreSportsResponse` |  |
| livescore | `livescore.team` | `livescore-team` | `GET /livescore/team` | `path` (query string required) | `ApiKeyAuth` | `LivescoreTeamResponse` |  |
