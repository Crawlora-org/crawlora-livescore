import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class LiveScoreClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-livescore-js/0.1.0" });
    this["competition"] = (...args) => this.request("livescore-competition", ...args);
    this["competitions"] = (...args) => this.request("livescore-competitions", ...args);
    this["liveScores"] = (...args) => this.request("livescore-live-scores", ...args);
    this["match"] = (...args) => this.request("livescore-match", ...args);
    this["matchStats"] = (...args) => this.request("livescore-match-stats", ...args);
    this["news"] = (...args) => this.request("livescore-news", ...args);
    this["newsArticle"] = (...args) => this.request("livescore-news-article", ...args);
    this["newsCategories"] = (...args) => this.request("livescore-news-categories", ...args);
    this["newsFeed"] = (...args) => this.request("livescore-news-feed", ...args);
    this["newsPublishers"] = (...args) => this.request("livescore-news-publishers", ...args);
    this["player"] = (...args) => this.request("livescore-player", ...args);
    this["scores"] = (...args) => this.request("livescore-scores", ...args);
    this["scoresToc"] = (...args) => this.request("livescore-scores-toc", ...args);
    this["search"] = (...args) => this.request("livescore-search", ...args);
    this["sports"] = (...args) => this.request("livescore-sports", ...args);
    this["team"] = (...args) => this.request("livescore-team", ...args);
  }
}

export { LiveScoreClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default LiveScoreClient;
