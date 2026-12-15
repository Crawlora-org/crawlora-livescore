<?php

declare(strict_types=1);

namespace Crawlora\Livescore;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'livescore';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 16;
    public const OPERATION_IDS = ["livescore-competition", "livescore-competitions", "livescore-live-scores", "livescore-match", "livescore-match-stats", "livescore-news", "livescore-news-article", "livescore-news-categories", "livescore-news-feed", "livescore-news-publishers", "livescore-player", "livescore-scores", "livescore-scores-toc", "livescore-search", "livescore-sports", "livescore-team"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"livescore-competition": {"bodyParam": null, "bodyRequired": false, "id": "livescore-competition", "method": "GET", "params": [{"description": "Three to five lowercase path segments following /en/, such as football/england/premier-league or football/england/premier-league/standings", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "football/england/premier-league"}], "path": "/livescore/competition", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-competitions": {"bodyParam": null, "bodyRequired": false, "id": "livescore-competitions", "method": "GET", "params": [], "path": "/livescore/competitions", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "livescore-live-scores": {"bodyParam": null, "bodyRequired": false, "id": "livescore-live-scores", "method": "GET", "params": [{"description": "LiveScore sport id", "enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "soccer"}, {"description": "UTC offset in hours from -12 through 14; defaults to 0", "in": "query", "maximum": 14, "minimum": -12, "name": "timezone_offset", "type": "integer"}, {"description": "Request a paged live feed; defaults to false", "in": "query", "name": "paging", "type": "boolean"}, {"description": "Section Id from the prior paged response, e.g. s-26031", "in": "query", "name": "cursor", "type": "string", "x-example": "s-26031"}, {"description": "Page direction in paged mode", "enum": ["down", "up"], "in": "query", "name": "direction", "type": "string"}], "path": "/livescore/live-scores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"in": "query", "name": "timezone_offset", "type": "integer"}, {"in": "query", "name": "paging", "type": "boolean"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["down", "up"], "in": "query", "name": "direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-match": {"bodyParam": null, "bodyRequired": false, "id": "livescore-match", "method": "GET", "params": [{"description": "Five path segments following /en/ in a LiveScore match URL", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "football/uefa-nations-league/league-b-group-3/austria-vs-israel/1738267"}], "path": "/livescore/match", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-match-stats": {"bodyParam": null, "bodyRequired": false, "id": "livescore-match-stats", "method": "GET", "params": [{"description": "Five-segment path after /en/ from a LiveScore match URL", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "football/uefa-nations-league/league-b-group-3/austria-vs-israel/1738267"}], "path": "/livescore/match-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-news": {"bodyParam": null, "bodyRequired": false, "id": "livescore-news", "method": "GET", "params": [{"description": "all or a lowercase path from /livescore/news-categories; up to six segments", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "football/premier-league"}], "path": "/livescore/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-news-article": {"bodyParam": null, "bodyRequired": false, "id": "livescore-news-article", "method": "GET", "params": [{"description": "Two to eight lowercase path segments after /en/news/, copied from an article slug", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "football/man-city-guilty-of-114-charges-what-happens-next-man-city-square"}], "path": "/livescore/news-article", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-news-categories": {"bodyParam": null, "bodyRequired": false, "id": "livescore-news-categories", "method": "GET", "params": [], "path": "/livescore/news-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "livescore-news-feed": {"bodyParam": null, "bodyRequired": false, "id": "livescore-news-feed", "method": "GET", "params": [{"default": false, "description": "Include full RSS article content when available", "in": "query", "name": "include_content", "type": "boolean"}], "path": "/livescore/news-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "include_content", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "livescore-news-publishers": {"bodyParam": null, "bodyRequired": false, "id": "livescore-news-publishers", "method": "GET", "params": [], "path": "/livescore/news-publishers", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "livescore-player": {"bodyParam": null, "bodyRequired": false, "id": "livescore-player", "method": "GET", "params": [{"description": "season-stats/player-slug/numeric-player-id path copied from a public LiveScore player link", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "season-stats/radek-vitek/56253"}], "path": "/livescore/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-scores": {"bodyParam": null, "bodyRequired": false, "id": "livescore-scores", "method": "GET", "params": [{"description": "LiveScore sport id", "enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "soccer"}, {"description": "Calendar date in YYYYMMDD format", "in": "query", "name": "date", "required": true, "type": "string", "x-example": "20260926"}, {"description": "UTC offset in hours from -12 through 14; defaults to 0", "in": "query", "maximum": 14, "minimum": -12, "name": "timezone_offset", "type": "integer"}, {"description": "Request one UI-style page; defaults to false (full-day feed)", "in": "query", "name": "paging", "type": "boolean"}, {"description": "Section Id from the prior paged response, e.g. s-26031", "in": "query", "name": "cursor", "type": "string", "x-example": "s-26031"}, {"description": "Page direction in paged mode", "enum": ["down", "up"], "in": "query", "name": "direction", "type": "string"}], "path": "/livescore/scores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"in": "query", "name": "date", "required": true, "type": "string"}, {"in": "query", "name": "timezone_offset", "type": "integer"}, {"in": "query", "name": "paging", "type": "boolean"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["down", "up"], "in": "query", "name": "direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-scores-toc": {"bodyParam": null, "bodyRequired": false, "id": "livescore-scores-toc", "method": "GET", "params": [{"description": "LiveScore sport id", "enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "soccer"}, {"description": "Calendar date in YYYYMMDD format", "in": "query", "name": "date", "required": true, "type": "string", "x-example": "20260926"}, {"description": "UTC offset in hours from -12 through 14; defaults to 0", "in": "query", "maximum": 14, "minimum": -12, "name": "timezone_offset", "type": "integer"}], "path": "/livescore/scores-toc", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"in": "query", "name": "date", "required": true, "type": "string"}, {"in": "query", "name": "timezone_offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "livescore-search": {"bodyParam": null, "bodyRequired": false, "id": "livescore-search", "method": "GET", "params": [{"description": "LiveScore sport token", "enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "soccer"}, {"description": "Optional free-text team, competition, or region term (up to 100 characters). Omit or leave empty to browse current results.", "in": "query", "maxLength": 100, "name": "query", "type": "string", "x-example": "Manchester City"}, {"description": "Optional results per section (1 to 100). Defaults to 10 for a text query or 50 when query is empty.", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer", "x-example": 50}], "path": "/livescore/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "livescore-sports": {"bodyParam": null, "bodyRequired": false, "id": "livescore-sports", "method": "GET", "params": [], "path": "/livescore/sports", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "livescore-team": {"bodyParam": null, "bodyRequired": false, "id": "livescore-team", "method": "GET", "params": [{"description": "Five to nine lowercase path segments following /en/ from a public LiveScore team page or linked tab", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "football/team/name/2909/stats/teams/70"}], "path": "/livescore/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-livescore-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function competition(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-competition", $params, $responseType);
    }
    public function competitions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-competitions", $params, $responseType);
    }
    public function live_scores(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-live-scores", $params, $responseType);
    }
    public function match(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-match", $params, $responseType);
    }
    public function match_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-match-stats", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-news", $params, $responseType);
    }
    public function news_article(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-news-article", $params, $responseType);
    }
    public function news_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-news-categories", $params, $responseType);
    }
    public function news_feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-news-feed", $params, $responseType);
    }
    public function news_publishers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-news-publishers", $params, $responseType);
    }
    public function player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-player", $params, $responseType);
    }
    public function scores(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-scores", $params, $responseType);
    }
    public function scores_toc(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-scores-toc", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-search", $params, $responseType);
    }
    public function sports(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-sports", $params, $responseType);
    }
    public function team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("livescore-team", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
