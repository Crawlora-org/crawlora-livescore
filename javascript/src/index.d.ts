import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class LiveScoreClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  competition(params: OperationParamsMap["livescore-competition"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  competitions(params?: OperationParamsMap["livescore-competitions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  liveScores(params: OperationParamsMap["livescore-live-scores"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  match(params: OperationParamsMap["livescore-match"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  matchStats(params: OperationParamsMap["livescore-match-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params: OperationParamsMap["livescore-news"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsArticle(params: OperationParamsMap["livescore-news-article"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsCategories(params?: OperationParamsMap["livescore-news-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsFeed(params?: OperationParamsMap["livescore-news-feed"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsPublishers(params?: OperationParamsMap["livescore-news-publishers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  player(params: OperationParamsMap["livescore-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scores(params: OperationParamsMap["livescore-scores"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scoresToc(params: OperationParamsMap["livescore-scores-toc"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["livescore-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sports(params?: OperationParamsMap["livescore-sports"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  team(params: OperationParamsMap["livescore-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  competition(params: OperationParamsMap["livescore-competition"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  competitions(params?: OperationParamsMap["livescore-competitions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  liveScores(params: OperationParamsMap["livescore-live-scores"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  match(params: OperationParamsMap["livescore-match"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  matchStats(params: OperationParamsMap["livescore-match-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params: OperationParamsMap["livescore-news"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsArticle(params: OperationParamsMap["livescore-news-article"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsCategories(params?: OperationParamsMap["livescore-news-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsFeed(params?: OperationParamsMap["livescore-news-feed"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsPublishers(params?: OperationParamsMap["livescore-news-publishers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  player(params: OperationParamsMap["livescore-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scores(params: OperationParamsMap["livescore-scores"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scoresToc(params: OperationParamsMap["livescore-scores-toc"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["livescore-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sports(params?: OperationParamsMap["livescore-sports"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  team(params: OperationParamsMap["livescore-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  competition(...args: OperationRequestArgs<"livescore-competition">): Promise<OperationResponseMap["livescore-competition"]>;
  competitions(...args: OperationRequestArgs<"livescore-competitions">): Promise<OperationResponseMap["livescore-competitions"]>;
  liveScores(...args: OperationRequestArgs<"livescore-live-scores">): Promise<OperationResponseMap["livescore-live-scores"]>;
  match(...args: OperationRequestArgs<"livescore-match">): Promise<OperationResponseMap["livescore-match"]>;
  matchStats(...args: OperationRequestArgs<"livescore-match-stats">): Promise<OperationResponseMap["livescore-match-stats"]>;
  news(...args: OperationRequestArgs<"livescore-news">): Promise<OperationResponseMap["livescore-news"]>;
  newsArticle(...args: OperationRequestArgs<"livescore-news-article">): Promise<OperationResponseMap["livescore-news-article"]>;
  newsCategories(...args: OperationRequestArgs<"livescore-news-categories">): Promise<OperationResponseMap["livescore-news-categories"]>;
  newsFeed(...args: OperationRequestArgs<"livescore-news-feed">): Promise<OperationResponseMap["livescore-news-feed"]>;
  newsPublishers(...args: OperationRequestArgs<"livescore-news-publishers">): Promise<OperationResponseMap["livescore-news-publishers"]>;
  player(...args: OperationRequestArgs<"livescore-player">): Promise<OperationResponseMap["livescore-player"]>;
  scores(...args: OperationRequestArgs<"livescore-scores">): Promise<OperationResponseMap["livescore-scores"]>;
  scoresToc(...args: OperationRequestArgs<"livescore-scores-toc">): Promise<OperationResponseMap["livescore-scores-toc"]>;
  search(...args: OperationRequestArgs<"livescore-search">): Promise<OperationResponseMap["livescore-search"]>;
  sports(...args: OperationRequestArgs<"livescore-sports">): Promise<OperationResponseMap["livescore-sports"]>;
  team(...args: OperationRequestArgs<"livescore-team">): Promise<OperationResponseMap["livescore-team"]>;
}
export { LiveScoreClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default LiveScoreClient;
