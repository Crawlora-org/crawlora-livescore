from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelLivescoreResponseDoc = TypedDict('ModelLivescoreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLivescoreSourceDataDoc],
    'msg': NotRequired[str],
}, total=False)

ModelLivescoreSourceDataDoc = TypedDict('ModelLivescoreSourceDataDoc', {
    'data': NotRequired[dict[str, Any]],
    'source_url': NotRequired[str],
}, total=False)

ModelLivescoreSportsResponseDoc = TypedDict('ModelLivescoreSportsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelLivescoreSportDoc = TypedDict('ModelLivescoreSportDoc', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLivescoreLivescoreSearchResponseDoc = TypedDict('ModelLivescoreLivescoreSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelLivescoreLivescoreNewsPublishersResponseDoc = TypedDict('ModelLivescoreLivescoreNewsPublishersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelLivescoreLivescoreNewsPublisherDoc = TypedDict('ModelLivescoreLivescoreNewsPublisherDoc', {
    'contact': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'telephone': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

ModelLivescoreLivescoreNewsFeedResponseDoc = TypedDict('ModelLivescoreLivescoreNewsFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelLivescoreLivescoreNewsFeedItemDoc = TypedDict('ModelLivescoreLivescoreNewsFeedItemDoc', {
    'author': NotRequired[str],
    'categories': NotRequired[list[str]],
    'content': NotRequired[str],
    'description': NotRequired[str],
    'guid': NotRequired[str],
    'link': NotRequired[str],
    'published_at': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelLivescoreNewsCategoriesResponseDoc = TypedDict('ModelLivescoreNewsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelLivescoreNewsCategoryDoc = TypedDict('ModelLivescoreNewsCategoryDoc', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

LivescoreCompetitionResponse = ModelLivescoreResponseDoc
LivescoreCompetitionParams = TypedDict('LivescoreCompetitionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

LivescoreCompetitionsResponse = ModelLivescoreResponseDoc
LivescoreCompetitionsParams = TypedDict('LivescoreCompetitionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LivescoreLiveScoresResponse = ModelLivescoreResponseDoc
LivescoreLiveScoresParams = TypedDict('LivescoreLiveScoresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'timezone_offset': NotRequired[int],
    'paging': NotRequired[bool],
    'cursor': NotRequired[str],
    'direction': NotRequired[Literal['down', 'up']],
}, total=False)

LivescoreMatchResponse = ModelLivescoreResponseDoc
LivescoreMatchParams = TypedDict('LivescoreMatchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

LivescoreMatchStatsResponse = ModelLivescoreResponseDoc
LivescoreMatchStatsParams = TypedDict('LivescoreMatchStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

LivescoreNewsResponse = ModelLivescoreResponseDoc
LivescoreNewsParams = TypedDict('LivescoreNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
}, total=False)

LivescoreNewsArticleResponse = ModelLivescoreResponseDoc
LivescoreNewsArticleParams = TypedDict('LivescoreNewsArticleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

LivescoreNewsCategoriesResponse = ModelLivescoreNewsCategoriesResponseDoc
LivescoreNewsCategoriesParams = TypedDict('LivescoreNewsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LivescoreNewsFeedResponse = ModelLivescoreLivescoreNewsFeedResponseDoc
LivescoreNewsFeedParams = TypedDict('LivescoreNewsFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'include_content': NotRequired[bool],
}, total=False)

LivescoreNewsPublishersResponse = ModelLivescoreLivescoreNewsPublishersResponseDoc
LivescoreNewsPublishersParams = TypedDict('LivescoreNewsPublishersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LivescorePlayerResponse = ModelLivescoreResponseDoc
LivescorePlayerParams = TypedDict('LivescorePlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

LivescoreScoresResponse = ModelLivescoreResponseDoc
LivescoreScoresParams = TypedDict('LivescoreScoresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'date': Required[str],
    'timezone_offset': NotRequired[int],
    'paging': NotRequired[bool],
    'cursor': NotRequired[str],
    'direction': NotRequired[Literal['down', 'up']],
}, total=False)

LivescoreScoresTocResponse = ModelLivescoreResponseDoc
LivescoreScoresTocParams = TypedDict('LivescoreScoresTocParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'date': Required[str],
    'timezone_offset': NotRequired[int],
}, total=False)

LivescoreSearchResponse = ModelLivescoreLivescoreSearchResponseDoc
LivescoreSearchParams = TypedDict('LivescoreSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'query': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LivescoreSportsResponse = ModelLivescoreSportsResponseDoc
LivescoreSportsParams = TypedDict('LivescoreSportsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LivescoreTeamResponse = ModelLivescoreResponseDoc
LivescoreTeamParams = TypedDict('LivescoreTeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
}, total=False)

class LivescoreGroup:
    @overload
    def competition(self, **params: Unpack[LivescoreCompetitionStreamParams]) -> BinaryIO: ...
    @overload
    def competition(self, **params: Unpack[LivescoreCompetitionTextResponseParams]) -> str: ...
    @overload
    def competition(self, **params: Unpack[LivescoreCompetitionDefaultParams]) -> LivescoreCompetitionResponse: ...
    @overload
    def competitions(self, **params: Unpack[LivescoreCompetitionsStreamParams]) -> BinaryIO: ...
    @overload
    def competitions(self, **params: Unpack[LivescoreCompetitionsTextResponseParams]) -> str: ...
    @overload
    def competitions(self, **params: Unpack[LivescoreCompetitionsDefaultParams]) -> LivescoreCompetitionsResponse: ...
    @overload
    def live_scores(self, **params: Unpack[LivescoreLiveScoresStreamParams]) -> BinaryIO: ...
    @overload
    def live_scores(self, **params: Unpack[LivescoreLiveScoresTextResponseParams]) -> str: ...
    @overload
    def live_scores(self, **params: Unpack[LivescoreLiveScoresDefaultParams]) -> LivescoreLiveScoresResponse: ...
    @overload
    def match(self, **params: Unpack[LivescoreMatchStreamParams]) -> BinaryIO: ...
    @overload
    def match(self, **params: Unpack[LivescoreMatchTextResponseParams]) -> str: ...
    @overload
    def match(self, **params: Unpack[LivescoreMatchDefaultParams]) -> LivescoreMatchResponse: ...
    @overload
    def match_stats(self, **params: Unpack[LivescoreMatchStatsStreamParams]) -> BinaryIO: ...
    @overload
    def match_stats(self, **params: Unpack[LivescoreMatchStatsTextResponseParams]) -> str: ...
    @overload
    def match_stats(self, **params: Unpack[LivescoreMatchStatsDefaultParams]) -> LivescoreMatchStatsResponse: ...
    @overload
    def news(self, **params: Unpack[LivescoreNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[LivescoreNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[LivescoreNewsDefaultParams]) -> LivescoreNewsResponse: ...
    @overload
    def news_article(self, **params: Unpack[LivescoreNewsArticleStreamParams]) -> BinaryIO: ...
    @overload
    def news_article(self, **params: Unpack[LivescoreNewsArticleTextResponseParams]) -> str: ...
    @overload
    def news_article(self, **params: Unpack[LivescoreNewsArticleDefaultParams]) -> LivescoreNewsArticleResponse: ...
    @overload
    def news_categories(self, **params: Unpack[LivescoreNewsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def news_categories(self, **params: Unpack[LivescoreNewsCategoriesTextResponseParams]) -> str: ...
    @overload
    def news_categories(self, **params: Unpack[LivescoreNewsCategoriesDefaultParams]) -> LivescoreNewsCategoriesResponse: ...
    @overload
    def news_feed(self, **params: Unpack[LivescoreNewsFeedStreamParams]) -> BinaryIO: ...
    @overload
    def news_feed(self, **params: Unpack[LivescoreNewsFeedTextResponseParams]) -> str: ...
    @overload
    def news_feed(self, **params: Unpack[LivescoreNewsFeedDefaultParams]) -> LivescoreNewsFeedResponse: ...
    @overload
    def news_publishers(self, **params: Unpack[LivescoreNewsPublishersStreamParams]) -> BinaryIO: ...
    @overload
    def news_publishers(self, **params: Unpack[LivescoreNewsPublishersTextResponseParams]) -> str: ...
    @overload
    def news_publishers(self, **params: Unpack[LivescoreNewsPublishersDefaultParams]) -> LivescoreNewsPublishersResponse: ...
    @overload
    def player(self, **params: Unpack[LivescorePlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[LivescorePlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[LivescorePlayerDefaultParams]) -> LivescorePlayerResponse: ...
    @overload
    def scores(self, **params: Unpack[LivescoreScoresStreamParams]) -> BinaryIO: ...
    @overload
    def scores(self, **params: Unpack[LivescoreScoresTextResponseParams]) -> str: ...
    @overload
    def scores(self, **params: Unpack[LivescoreScoresDefaultParams]) -> LivescoreScoresResponse: ...
    @overload
    def scores_toc(self, **params: Unpack[LivescoreScoresTocStreamParams]) -> BinaryIO: ...
    @overload
    def scores_toc(self, **params: Unpack[LivescoreScoresTocTextResponseParams]) -> str: ...
    @overload
    def scores_toc(self, **params: Unpack[LivescoreScoresTocDefaultParams]) -> LivescoreScoresTocResponse: ...
    @overload
    def search(self, **params: Unpack[LivescoreSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[LivescoreSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[LivescoreSearchDefaultParams]) -> LivescoreSearchResponse: ...
    @overload
    def sports(self, **params: Unpack[LivescoreSportsStreamParams]) -> BinaryIO: ...
    @overload
    def sports(self, **params: Unpack[LivescoreSportsTextResponseParams]) -> str: ...
    @overload
    def sports(self, **params: Unpack[LivescoreSportsDefaultParams]) -> LivescoreSportsResponse: ...
    @overload
    def team(self, **params: Unpack[LivescoreTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[LivescoreTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[LivescoreTeamDefaultParams]) -> LivescoreTeamResponse: ...

OperationId = Literal[
    'livescore-competition',
    'livescore-competitions',
    'livescore-live-scores',
    'livescore-match',
    'livescore-match-stats',
    'livescore-news',
    'livescore-news-article',
    'livescore-news-categories',
    'livescore-news-feed',
    'livescore-news-publishers',
    'livescore-player',
    'livescore-scores',
    'livescore-scores-toc',
    'livescore-search',
    'livescore-sports',
    'livescore-team',
]

class CrawloraClient:
    livescore: LivescoreGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-competition'],
        params: LivescoreCompetitionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreCompetitionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-competitions'],
        params: LivescoreCompetitionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreCompetitionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-live-scores'],
        params: LivescoreLiveScoresParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreLiveScoresResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-match'],
        params: LivescoreMatchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreMatchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-match-stats'],
        params: LivescoreMatchStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreMatchStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-news'],
        params: LivescoreNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-news-article'],
        params: LivescoreNewsArticleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreNewsArticleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-news-categories'],
        params: LivescoreNewsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreNewsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-news-feed'],
        params: LivescoreNewsFeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreNewsFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-news-publishers'],
        params: LivescoreNewsPublishersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreNewsPublishersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-player'],
        params: LivescorePlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescorePlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-scores'],
        params: LivescoreScoresParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreScoresResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-scores-toc'],
        params: LivescoreScoresTocParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreScoresTocResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-search'],
        params: LivescoreSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-sports'],
        params: LivescoreSportsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreSportsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['livescore-team'],
        params: LivescoreTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreTeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-competition'],
        params: LivescoreCompetitionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreCompetitionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-competitions'],
        params: LivescoreCompetitionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreCompetitionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-live-scores'],
        params: LivescoreLiveScoresParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreLiveScoresResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-match'],
        params: LivescoreMatchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreMatchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-match-stats'],
        params: LivescoreMatchStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreMatchStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-news'],
        params: LivescoreNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-news-article'],
        params: LivescoreNewsArticleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreNewsArticleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-news-categories'],
        params: LivescoreNewsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreNewsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-news-feed'],
        params: LivescoreNewsFeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreNewsFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-news-publishers'],
        params: LivescoreNewsPublishersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreNewsPublishersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-player'],
        params: LivescorePlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescorePlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-scores'],
        params: LivescoreScoresParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreScoresResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-scores-toc'],
        params: LivescoreScoresTocParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreScoresTocResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-search'],
        params: LivescoreSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-sports'],
        params: LivescoreSportsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreSportsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['livescore-team'],
        params: LivescoreTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LivescoreTeamResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class LiveScoreClient(CrawloraClient):
    def __enter__(self) -> LiveScoreClient: ...
    @overload
    def competition(self, **params: Unpack[LivescoreCompetitionStreamParams]) -> BinaryIO: ...
    @overload
    def competition(self, **params: Unpack[LivescoreCompetitionTextResponseParams]) -> str: ...
    @overload
    def competition(self, **params: Unpack[LivescoreCompetitionDefaultParams]) -> LivescoreCompetitionResponse: ...
    @overload
    def competitions(self, **params: Unpack[LivescoreCompetitionsStreamParams]) -> BinaryIO: ...
    @overload
    def competitions(self, **params: Unpack[LivescoreCompetitionsTextResponseParams]) -> str: ...
    @overload
    def competitions(self, **params: Unpack[LivescoreCompetitionsDefaultParams]) -> LivescoreCompetitionsResponse: ...
    @overload
    def live_scores(self, **params: Unpack[LivescoreLiveScoresStreamParams]) -> BinaryIO: ...
    @overload
    def live_scores(self, **params: Unpack[LivescoreLiveScoresTextResponseParams]) -> str: ...
    @overload
    def live_scores(self, **params: Unpack[LivescoreLiveScoresDefaultParams]) -> LivescoreLiveScoresResponse: ...
    @overload
    def match(self, **params: Unpack[LivescoreMatchStreamParams]) -> BinaryIO: ...
    @overload
    def match(self, **params: Unpack[LivescoreMatchTextResponseParams]) -> str: ...
    @overload
    def match(self, **params: Unpack[LivescoreMatchDefaultParams]) -> LivescoreMatchResponse: ...
    @overload
    def match_stats(self, **params: Unpack[LivescoreMatchStatsStreamParams]) -> BinaryIO: ...
    @overload
    def match_stats(self, **params: Unpack[LivescoreMatchStatsTextResponseParams]) -> str: ...
    @overload
    def match_stats(self, **params: Unpack[LivescoreMatchStatsDefaultParams]) -> LivescoreMatchStatsResponse: ...
    @overload
    def news(self, **params: Unpack[LivescoreNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[LivescoreNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[LivescoreNewsDefaultParams]) -> LivescoreNewsResponse: ...
    @overload
    def news_article(self, **params: Unpack[LivescoreNewsArticleStreamParams]) -> BinaryIO: ...
    @overload
    def news_article(self, **params: Unpack[LivescoreNewsArticleTextResponseParams]) -> str: ...
    @overload
    def news_article(self, **params: Unpack[LivescoreNewsArticleDefaultParams]) -> LivescoreNewsArticleResponse: ...
    @overload
    def news_categories(self, **params: Unpack[LivescoreNewsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def news_categories(self, **params: Unpack[LivescoreNewsCategoriesTextResponseParams]) -> str: ...
    @overload
    def news_categories(self, **params: Unpack[LivescoreNewsCategoriesDefaultParams]) -> LivescoreNewsCategoriesResponse: ...
    @overload
    def news_feed(self, **params: Unpack[LivescoreNewsFeedStreamParams]) -> BinaryIO: ...
    @overload
    def news_feed(self, **params: Unpack[LivescoreNewsFeedTextResponseParams]) -> str: ...
    @overload
    def news_feed(self, **params: Unpack[LivescoreNewsFeedDefaultParams]) -> LivescoreNewsFeedResponse: ...
    @overload
    def news_publishers(self, **params: Unpack[LivescoreNewsPublishersStreamParams]) -> BinaryIO: ...
    @overload
    def news_publishers(self, **params: Unpack[LivescoreNewsPublishersTextResponseParams]) -> str: ...
    @overload
    def news_publishers(self, **params: Unpack[LivescoreNewsPublishersDefaultParams]) -> LivescoreNewsPublishersResponse: ...
    @overload
    def player(self, **params: Unpack[LivescorePlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[LivescorePlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[LivescorePlayerDefaultParams]) -> LivescorePlayerResponse: ...
    @overload
    def scores(self, **params: Unpack[LivescoreScoresStreamParams]) -> BinaryIO: ...
    @overload
    def scores(self, **params: Unpack[LivescoreScoresTextResponseParams]) -> str: ...
    @overload
    def scores(self, **params: Unpack[LivescoreScoresDefaultParams]) -> LivescoreScoresResponse: ...
    @overload
    def scores_toc(self, **params: Unpack[LivescoreScoresTocStreamParams]) -> BinaryIO: ...
    @overload
    def scores_toc(self, **params: Unpack[LivescoreScoresTocTextResponseParams]) -> str: ...
    @overload
    def scores_toc(self, **params: Unpack[LivescoreScoresTocDefaultParams]) -> LivescoreScoresTocResponse: ...
    @overload
    def search(self, **params: Unpack[LivescoreSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[LivescoreSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[LivescoreSearchDefaultParams]) -> LivescoreSearchResponse: ...
    @overload
    def sports(self, **params: Unpack[LivescoreSportsStreamParams]) -> BinaryIO: ...
    @overload
    def sports(self, **params: Unpack[LivescoreSportsTextResponseParams]) -> str: ...
    @overload
    def sports(self, **params: Unpack[LivescoreSportsDefaultParams]) -> LivescoreSportsResponse: ...
    @overload
    def team(self, **params: Unpack[LivescoreTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[LivescoreTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[LivescoreTeamDefaultParams]) -> LivescoreTeamResponse: ...

class AsyncLiveScoreClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncLiveScoreClient: ...
    livescore: _AsyncLivescoreGroup
    @overload
    async def competition(self, **params: Unpack[LivescoreCompetitionStreamParams]) -> BinaryIO: ...
    @overload
    async def competition(self, **params: Unpack[LivescoreCompetitionTextResponseParams]) -> str: ...
    @overload
    async def competition(self, **params: Unpack[LivescoreCompetitionDefaultParams]) -> LivescoreCompetitionResponse: ...
    @overload
    async def competitions(self, **params: Unpack[LivescoreCompetitionsStreamParams]) -> BinaryIO: ...
    @overload
    async def competitions(self, **params: Unpack[LivescoreCompetitionsTextResponseParams]) -> str: ...
    @overload
    async def competitions(self, **params: Unpack[LivescoreCompetitionsDefaultParams]) -> LivescoreCompetitionsResponse: ...
    @overload
    async def live_scores(self, **params: Unpack[LivescoreLiveScoresStreamParams]) -> BinaryIO: ...
    @overload
    async def live_scores(self, **params: Unpack[LivescoreLiveScoresTextResponseParams]) -> str: ...
    @overload
    async def live_scores(self, **params: Unpack[LivescoreLiveScoresDefaultParams]) -> LivescoreLiveScoresResponse: ...
    @overload
    async def match(self, **params: Unpack[LivescoreMatchStreamParams]) -> BinaryIO: ...
    @overload
    async def match(self, **params: Unpack[LivescoreMatchTextResponseParams]) -> str: ...
    @overload
    async def match(self, **params: Unpack[LivescoreMatchDefaultParams]) -> LivescoreMatchResponse: ...
    @overload
    async def match_stats(self, **params: Unpack[LivescoreMatchStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def match_stats(self, **params: Unpack[LivescoreMatchStatsTextResponseParams]) -> str: ...
    @overload
    async def match_stats(self, **params: Unpack[LivescoreMatchStatsDefaultParams]) -> LivescoreMatchStatsResponse: ...
    @overload
    async def news(self, **params: Unpack[LivescoreNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[LivescoreNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[LivescoreNewsDefaultParams]) -> LivescoreNewsResponse: ...
    @overload
    async def news_article(self, **params: Unpack[LivescoreNewsArticleStreamParams]) -> BinaryIO: ...
    @overload
    async def news_article(self, **params: Unpack[LivescoreNewsArticleTextResponseParams]) -> str: ...
    @overload
    async def news_article(self, **params: Unpack[LivescoreNewsArticleDefaultParams]) -> LivescoreNewsArticleResponse: ...
    @overload
    async def news_categories(self, **params: Unpack[LivescoreNewsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def news_categories(self, **params: Unpack[LivescoreNewsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def news_categories(self, **params: Unpack[LivescoreNewsCategoriesDefaultParams]) -> LivescoreNewsCategoriesResponse: ...
    @overload
    async def news_feed(self, **params: Unpack[LivescoreNewsFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def news_feed(self, **params: Unpack[LivescoreNewsFeedTextResponseParams]) -> str: ...
    @overload
    async def news_feed(self, **params: Unpack[LivescoreNewsFeedDefaultParams]) -> LivescoreNewsFeedResponse: ...
    @overload
    async def news_publishers(self, **params: Unpack[LivescoreNewsPublishersStreamParams]) -> BinaryIO: ...
    @overload
    async def news_publishers(self, **params: Unpack[LivescoreNewsPublishersTextResponseParams]) -> str: ...
    @overload
    async def news_publishers(self, **params: Unpack[LivescoreNewsPublishersDefaultParams]) -> LivescoreNewsPublishersResponse: ...
    @overload
    async def player(self, **params: Unpack[LivescorePlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[LivescorePlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[LivescorePlayerDefaultParams]) -> LivescorePlayerResponse: ...
    @overload
    async def scores(self, **params: Unpack[LivescoreScoresStreamParams]) -> BinaryIO: ...
    @overload
    async def scores(self, **params: Unpack[LivescoreScoresTextResponseParams]) -> str: ...
    @overload
    async def scores(self, **params: Unpack[LivescoreScoresDefaultParams]) -> LivescoreScoresResponse: ...
    @overload
    async def scores_toc(self, **params: Unpack[LivescoreScoresTocStreamParams]) -> BinaryIO: ...
    @overload
    async def scores_toc(self, **params: Unpack[LivescoreScoresTocTextResponseParams]) -> str: ...
    @overload
    async def scores_toc(self, **params: Unpack[LivescoreScoresTocDefaultParams]) -> LivescoreScoresTocResponse: ...
    @overload
    async def search(self, **params: Unpack[LivescoreSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[LivescoreSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[LivescoreSearchDefaultParams]) -> LivescoreSearchResponse: ...
    @overload
    async def sports(self, **params: Unpack[LivescoreSportsStreamParams]) -> BinaryIO: ...
    @overload
    async def sports(self, **params: Unpack[LivescoreSportsTextResponseParams]) -> str: ...
    @overload
    async def sports(self, **params: Unpack[LivescoreSportsDefaultParams]) -> LivescoreSportsResponse: ...
    @overload
    async def team(self, **params: Unpack[LivescoreTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[LivescoreTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[LivescoreTeamDefaultParams]) -> LivescoreTeamResponse: ...

class _AsyncLivescoreGroup:
    @overload
    async def competition(self, **params: Unpack[LivescoreCompetitionStreamParams]) -> BinaryIO: ...
    @overload
    async def competition(self, **params: Unpack[LivescoreCompetitionTextResponseParams]) -> str: ...
    @overload
    async def competition(self, **params: Unpack[LivescoreCompetitionDefaultParams]) -> LivescoreCompetitionResponse: ...
    @overload
    async def competitions(self, **params: Unpack[LivescoreCompetitionsStreamParams]) -> BinaryIO: ...
    @overload
    async def competitions(self, **params: Unpack[LivescoreCompetitionsTextResponseParams]) -> str: ...
    @overload
    async def competitions(self, **params: Unpack[LivescoreCompetitionsDefaultParams]) -> LivescoreCompetitionsResponse: ...
    @overload
    async def live_scores(self, **params: Unpack[LivescoreLiveScoresStreamParams]) -> BinaryIO: ...
    @overload
    async def live_scores(self, **params: Unpack[LivescoreLiveScoresTextResponseParams]) -> str: ...
    @overload
    async def live_scores(self, **params: Unpack[LivescoreLiveScoresDefaultParams]) -> LivescoreLiveScoresResponse: ...
    @overload
    async def match(self, **params: Unpack[LivescoreMatchStreamParams]) -> BinaryIO: ...
    @overload
    async def match(self, **params: Unpack[LivescoreMatchTextResponseParams]) -> str: ...
    @overload
    async def match(self, **params: Unpack[LivescoreMatchDefaultParams]) -> LivescoreMatchResponse: ...
    @overload
    async def match_stats(self, **params: Unpack[LivescoreMatchStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def match_stats(self, **params: Unpack[LivescoreMatchStatsTextResponseParams]) -> str: ...
    @overload
    async def match_stats(self, **params: Unpack[LivescoreMatchStatsDefaultParams]) -> LivescoreMatchStatsResponse: ...
    @overload
    async def news(self, **params: Unpack[LivescoreNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[LivescoreNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[LivescoreNewsDefaultParams]) -> LivescoreNewsResponse: ...
    @overload
    async def news_article(self, **params: Unpack[LivescoreNewsArticleStreamParams]) -> BinaryIO: ...
    @overload
    async def news_article(self, **params: Unpack[LivescoreNewsArticleTextResponseParams]) -> str: ...
    @overload
    async def news_article(self, **params: Unpack[LivescoreNewsArticleDefaultParams]) -> LivescoreNewsArticleResponse: ...
    @overload
    async def news_categories(self, **params: Unpack[LivescoreNewsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def news_categories(self, **params: Unpack[LivescoreNewsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def news_categories(self, **params: Unpack[LivescoreNewsCategoriesDefaultParams]) -> LivescoreNewsCategoriesResponse: ...
    @overload
    async def news_feed(self, **params: Unpack[LivescoreNewsFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def news_feed(self, **params: Unpack[LivescoreNewsFeedTextResponseParams]) -> str: ...
    @overload
    async def news_feed(self, **params: Unpack[LivescoreNewsFeedDefaultParams]) -> LivescoreNewsFeedResponse: ...
    @overload
    async def news_publishers(self, **params: Unpack[LivescoreNewsPublishersStreamParams]) -> BinaryIO: ...
    @overload
    async def news_publishers(self, **params: Unpack[LivescoreNewsPublishersTextResponseParams]) -> str: ...
    @overload
    async def news_publishers(self, **params: Unpack[LivescoreNewsPublishersDefaultParams]) -> LivescoreNewsPublishersResponse: ...
    @overload
    async def player(self, **params: Unpack[LivescorePlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[LivescorePlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[LivescorePlayerDefaultParams]) -> LivescorePlayerResponse: ...
    @overload
    async def scores(self, **params: Unpack[LivescoreScoresStreamParams]) -> BinaryIO: ...
    @overload
    async def scores(self, **params: Unpack[LivescoreScoresTextResponseParams]) -> str: ...
    @overload
    async def scores(self, **params: Unpack[LivescoreScoresDefaultParams]) -> LivescoreScoresResponse: ...
    @overload
    async def scores_toc(self, **params: Unpack[LivescoreScoresTocStreamParams]) -> BinaryIO: ...
    @overload
    async def scores_toc(self, **params: Unpack[LivescoreScoresTocTextResponseParams]) -> str: ...
    @overload
    async def scores_toc(self, **params: Unpack[LivescoreScoresTocDefaultParams]) -> LivescoreScoresTocResponse: ...
    @overload
    async def search(self, **params: Unpack[LivescoreSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[LivescoreSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[LivescoreSearchDefaultParams]) -> LivescoreSearchResponse: ...
    @overload
    async def sports(self, **params: Unpack[LivescoreSportsStreamParams]) -> BinaryIO: ...
    @overload
    async def sports(self, **params: Unpack[LivescoreSportsTextResponseParams]) -> str: ...
    @overload
    async def sports(self, **params: Unpack[LivescoreSportsDefaultParams]) -> LivescoreSportsResponse: ...
    @overload
    async def team(self, **params: Unpack[LivescoreTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[LivescoreTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[LivescoreTeamDefaultParams]) -> LivescoreTeamResponse: ...

LivescoreCompetitionDefaultParams = TypedDict('LivescoreCompetitionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

LivescoreCompetitionTextResponseParams = TypedDict('LivescoreCompetitionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

LivescoreCompetitionStreamParams = TypedDict('LivescoreCompetitionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

LivescoreCompetitionsDefaultParams = TypedDict('LivescoreCompetitionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LivescoreCompetitionsTextResponseParams = TypedDict('LivescoreCompetitionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LivescoreCompetitionsStreamParams = TypedDict('LivescoreCompetitionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LivescoreLiveScoresDefaultParams = TypedDict('LivescoreLiveScoresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'timezone_offset': NotRequired[int],
    'paging': NotRequired[bool],
    'cursor': NotRequired[str],
    'direction': NotRequired[Literal['down', 'up']],
}, total=False)

LivescoreLiveScoresTextResponseParams = TypedDict('LivescoreLiveScoresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'timezone_offset': NotRequired[int],
    'paging': NotRequired[bool],
    'cursor': NotRequired[str],
    'direction': NotRequired[Literal['down', 'up']],
}, total=False)

LivescoreLiveScoresStreamParams = TypedDict('LivescoreLiveScoresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'timezone_offset': NotRequired[int],
    'paging': NotRequired[bool],
    'cursor': NotRequired[str],
    'direction': NotRequired[Literal['down', 'up']],
}, total=False)

LivescoreMatchDefaultParams = TypedDict('LivescoreMatchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

LivescoreMatchTextResponseParams = TypedDict('LivescoreMatchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

LivescoreMatchStreamParams = TypedDict('LivescoreMatchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

LivescoreMatchStatsDefaultParams = TypedDict('LivescoreMatchStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

LivescoreMatchStatsTextResponseParams = TypedDict('LivescoreMatchStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

LivescoreMatchStatsStreamParams = TypedDict('LivescoreMatchStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

LivescoreNewsDefaultParams = TypedDict('LivescoreNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
}, total=False)

LivescoreNewsTextResponseParams = TypedDict('LivescoreNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
}, total=False)

LivescoreNewsStreamParams = TypedDict('LivescoreNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
}, total=False)

LivescoreNewsArticleDefaultParams = TypedDict('LivescoreNewsArticleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

LivescoreNewsArticleTextResponseParams = TypedDict('LivescoreNewsArticleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

LivescoreNewsArticleStreamParams = TypedDict('LivescoreNewsArticleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

LivescoreNewsCategoriesDefaultParams = TypedDict('LivescoreNewsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LivescoreNewsCategoriesTextResponseParams = TypedDict('LivescoreNewsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LivescoreNewsCategoriesStreamParams = TypedDict('LivescoreNewsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LivescoreNewsFeedDefaultParams = TypedDict('LivescoreNewsFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'include_content': NotRequired[bool],
}, total=False)

LivescoreNewsFeedTextResponseParams = TypedDict('LivescoreNewsFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'include_content': NotRequired[bool],
}, total=False)

LivescoreNewsFeedStreamParams = TypedDict('LivescoreNewsFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'include_content': NotRequired[bool],
}, total=False)

LivescoreNewsPublishersDefaultParams = TypedDict('LivescoreNewsPublishersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LivescoreNewsPublishersTextResponseParams = TypedDict('LivescoreNewsPublishersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LivescoreNewsPublishersStreamParams = TypedDict('LivescoreNewsPublishersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LivescorePlayerDefaultParams = TypedDict('LivescorePlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

LivescorePlayerTextResponseParams = TypedDict('LivescorePlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

LivescorePlayerStreamParams = TypedDict('LivescorePlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)

LivescoreScoresDefaultParams = TypedDict('LivescoreScoresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'date': Required[str],
    'timezone_offset': NotRequired[int],
    'paging': NotRequired[bool],
    'cursor': NotRequired[str],
    'direction': NotRequired[Literal['down', 'up']],
}, total=False)

LivescoreScoresTextResponseParams = TypedDict('LivescoreScoresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'date': Required[str],
    'timezone_offset': NotRequired[int],
    'paging': NotRequired[bool],
    'cursor': NotRequired[str],
    'direction': NotRequired[Literal['down', 'up']],
}, total=False)

LivescoreScoresStreamParams = TypedDict('LivescoreScoresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'date': Required[str],
    'timezone_offset': NotRequired[int],
    'paging': NotRequired[bool],
    'cursor': NotRequired[str],
    'direction': NotRequired[Literal['down', 'up']],
}, total=False)

LivescoreScoresTocDefaultParams = TypedDict('LivescoreScoresTocDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'date': Required[str],
    'timezone_offset': NotRequired[int],
}, total=False)

LivescoreScoresTocTextResponseParams = TypedDict('LivescoreScoresTocTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'date': Required[str],
    'timezone_offset': NotRequired[int],
}, total=False)

LivescoreScoresTocStreamParams = TypedDict('LivescoreScoresTocStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'date': Required[str],
    'timezone_offset': NotRequired[int],
}, total=False)

LivescoreSearchDefaultParams = TypedDict('LivescoreSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'query': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LivescoreSearchTextResponseParams = TypedDict('LivescoreSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'query': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LivescoreSearchStreamParams = TypedDict('LivescoreSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['soccer', 'hockey', 'basketball', 'tennis', 'cricket']],
    'query': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LivescoreSportsDefaultParams = TypedDict('LivescoreSportsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LivescoreSportsTextResponseParams = TypedDict('LivescoreSportsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LivescoreSportsStreamParams = TypedDict('LivescoreSportsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LivescoreTeamDefaultParams = TypedDict('LivescoreTeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
}, total=False)

LivescoreTeamTextResponseParams = TypedDict('LivescoreTeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
}, total=False)

LivescoreTeamStreamParams = TypedDict('LivescoreTeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
}, total=False)
