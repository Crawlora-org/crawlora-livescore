# Crawlora LiveScore Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `16`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| livescore | `livescore.competition` | `livescore-competition` | `GET /livescore/competition` | `path` (query String required) | `ApiKeyAuth` | `LivescoreCompetitionResponse` |  |
| livescore | `livescore.competitions` | `livescore-competitions` | `GET /livescore/competitions` | none | `ApiKeyAuth` | `LivescoreCompetitionsResponse` |  |
| livescore | `livescore.live_scores` | `livescore-live-scores` | `GET /livescore/live-scores` | `sport` (query String enum{soccer, hockey, basketball, tennis, cricket} required)<br>`timezone_offset` (query i64)<br>`paging` (query bool)<br>`cursor` (query String)<br>`direction` (query String enum{down, up}) | `ApiKeyAuth` | `LivescoreLiveScoresResponse` |  |
| livescore | `livescore.match_` | `livescore-match` | `GET /livescore/match` | `path` (query String required) | `ApiKeyAuth` | `LivescoreMatchResponse` |  |
| livescore | `livescore.match_stats` | `livescore-match-stats` | `GET /livescore/match-stats` | `path` (query String required) | `ApiKeyAuth` | `LivescoreMatchStatsResponse` |  |
| livescore | `livescore.news` | `livescore-news` | `GET /livescore/news` | `category` (query String required) | `ApiKeyAuth` | `LivescoreNewsResponse` |  |
| livescore | `livescore.news_article` | `livescore-news-article` | `GET /livescore/news-article` | `path` (query String required) | `ApiKeyAuth` | `LivescoreNewsArticleResponse` |  |
| livescore | `livescore.news_categories` | `livescore-news-categories` | `GET /livescore/news-categories` | none | `ApiKeyAuth` | `LivescoreNewsCategoriesResponse` |  |
| livescore | `livescore.news_feed` | `livescore-news-feed` | `GET /livescore/news-feed` | `include_content` (query bool) | `ApiKeyAuth` | `LivescoreNewsFeedResponse` |  |
| livescore | `livescore.news_publishers` | `livescore-news-publishers` | `GET /livescore/news-publishers` | none | `ApiKeyAuth` | `LivescoreNewsPublishersResponse` |  |
| livescore | `livescore.player` | `livescore-player` | `GET /livescore/player` | `path` (query String required) | `ApiKeyAuth` | `LivescorePlayerResponse` |  |
| livescore | `livescore.scores` | `livescore-scores` | `GET /livescore/scores` | `sport` (query String enum{soccer, hockey, basketball, tennis, cricket} required)<br>`date` (query String required)<br>`timezone_offset` (query i64)<br>`paging` (query bool)<br>`cursor` (query String)<br>`direction` (query String enum{down, up}) | `ApiKeyAuth` | `LivescoreScoresResponse` |  |
| livescore | `livescore.scores_toc` | `livescore-scores-toc` | `GET /livescore/scores-toc` | `sport` (query String enum{soccer, hockey, basketball, tennis, cricket} required)<br>`date` (query String required)<br>`timezone_offset` (query i64) | `ApiKeyAuth` | `LivescoreScoresTocResponse` |  |
| livescore | `livescore.search` | `livescore-search` | `GET /livescore/search` | `sport` (query String enum{soccer, hockey, basketball, tennis, cricket} required)<br>`query` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `LivescoreSearchResponse` |  |
| livescore | `livescore.sports` | `livescore-sports` | `GET /livescore/sports` | none | `ApiKeyAuth` | `LivescoreSportsResponse` |  |
| livescore | `livescore.team` | `livescore-team` | `GET /livescore/team` | `path` (query String required) | `ApiKeyAuth` | `LivescoreTeamResponse` |  |
