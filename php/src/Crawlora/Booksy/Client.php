<?php

declare(strict_types=1);

namespace Crawlora\Booksy;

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

    public const PLATFORM = 'booksy';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 7;
    public const OPERATION_IDS = ["booksy-business", "booksy-business-review-photos", "booksy-business-reviews", "booksy-businesses", "booksy-categories", "booksy-treatment-hints", "booksy-treatments"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"booksy-business": {"bodyParam": null, "bodyRequired": false, "id": "booksy-business", "method": "GET", "params": [{"description": "Numeric Booksy business id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 481342}, {"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}], "path": "/booksy/business", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "booksy-business-review-photos": {"bodyParam": null, "bodyRequired": false, "id": "booksy-business-review-photos", "method": "GET", "params": [{"description": "Numeric Booksy business id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 481342}, {"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "1-based page, default 1, maximum 1000", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Photos per page, default 20, maximum 100", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}], "path": "/booksy/business-review-photos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "booksy-business-reviews": {"bodyParam": null, "bodyRequired": false, "id": "booksy-business-reviews", "method": "GET", "params": [{"description": "Numeric Booksy business id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 481342}, {"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "1-based page, default 1, maximum 1000", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Reviews per page, default 20, maximum 100", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "Review order; newest is the default", "enum": ["newest", "oldest", "highest_rated", "lowest_rated"], "in": "query", "name": "sort", "type": "string", "x-example": "newest"}, {"description": "Star ratings to keep, comma-separated values 1 to 5", "in": "query", "name": "rating", "type": "string", "x-example": "1,2"}, {"description": "Staff ids from reviews[].staff[].id, comma-separated, at most 50", "in": "query", "name": "staffer_ids", "type": "string", "x-example": "1360048"}], "path": "/booksy/business-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["newest", "oldest", "highest_rated", "lowest_rated"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "staffer_ids", "type": "string"}], "security": ["ApiKeyAuth"]}, "booksy-businesses": {"bodyParam": null, "bodyRequired": false, "id": "booksy-businesses", "method": "GET", "params": [{"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Records per page, default 20, maximum 100", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "Top-level category id from booksy-categories (integer, not a slug)", "in": "query", "name": "category", "type": "integer", "x-example": 6}, {"description": "Treatment id from booksy-treatment-hints (integer, not a slug)", "in": "query", "name": "treatment", "type": "integer", "x-example": 363}, {"description": "Free-text search term; at least one of category, treatment or query is required", "in": "query", "name": "query", "type": "string", "x-example": "braids"}, {"description": "Booksy location id, e.g. 30067 for New York City", "in": "query", "name": "location_id", "type": "integer", "x-example": 30067}, {"description": "Location name for the server to resolve, e.g. New York City", "in": "query", "name": "location_name", "type": "string", "x-example": "New York City"}, {"description": "Listing order; distance needs a location, score is the default ranking, by_ids requires business_ids", "enum": ["distance", "score", "top_rated", "by_ids"], "in": "query", "name": "sort_order", "type": "string", "x-example": "distance"}, {"description": "Ranking personalisation for a stated client gender; reorders but does not filter", "enum": ["M", "F", "R"], "in": "query", "name": "gender", "type": "string", "x-example": "F"}, {"description": "Only businesses open now", "in": "query", "name": "open_now", "type": "boolean", "x-example": true}, {"description": "Only businesses running a special offer", "in": "query", "name": "has_special_offers", "type": "boolean", "x-example": true}, {"description": "Only businesses with online services", "in": "query", "name": "has_online_services", "type": "boolean", "x-example": true}, {"description": "Only businesses that accept Booksy Pay", "in": "query", "name": "accept_booksy_pay", "type": "boolean", "x-example": true}, {"description": "Only businesses that accept Booksy gift cards", "in": "query", "name": "accept_booksy_gift_cards", "type": "boolean", "x-example": true}, {"description": "Only businesses with traveling (mobile) services", "in": "query", "name": "has_traveling_services", "type": "boolean", "x-example": true}, {"description": "Comma-separated business ids for a bulk lookup, at most 100; required with sort_order=by_ids", "in": "query", "name": "business_ids", "type": "string", "x-example": "421547,646877"}], "path": "/booksy/businesses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "category", "type": "integer"}, {"in": "query", "name": "treatment", "type": "integer"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "location_id", "type": "integer"}, {"in": "query", "name": "location_name", "type": "string"}, {"enum": ["distance", "score", "top_rated", "by_ids"], "in": "query", "name": "sort_order", "type": "string"}, {"enum": ["M", "F", "R"], "in": "query", "name": "gender", "type": "string"}, {"in": "query", "name": "open_now", "type": "boolean"}, {"in": "query", "name": "has_special_offers", "type": "boolean"}, {"in": "query", "name": "has_online_services", "type": "boolean"}, {"in": "query", "name": "accept_booksy_pay", "type": "boolean"}, {"in": "query", "name": "accept_booksy_gift_cards", "type": "boolean"}, {"in": "query", "name": "has_traveling_services", "type": "boolean"}, {"in": "query", "name": "business_ids", "type": "string"}], "security": ["ApiKeyAuth"]}, "booksy-categories": {"bodyParam": null, "bodyRequired": false, "id": "booksy-categories", "method": "GET", "params": [{"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}], "path": "/booksy/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "booksy-treatment-hints": {"bodyParam": null, "bodyRequired": false, "id": "booksy-treatment-hints", "method": "GET", "params": [{"description": "Search text that seeds the hint lookup", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "haircut"}, {"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}], "path": "/booksy/treatment-hints", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "booksy-treatments": {"bodyParam": null, "bodyRequired": false, "id": "booksy-treatments", "method": "GET", "params": [{"description": "Top-level category id from booksy-categories (integer, not a slug)", "in": "query", "name": "category", "type": "integer", "x-example": 6}, {"description": "Treatments to return, 1 to 40; defaults to 40, the upstream cap", "in": "query", "name": "limit", "type": "integer", "x-example": 40}, {"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}], "path": "/booksy/treatments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-booksy-php/0.1.0',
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

    public function business(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("booksy-business", $params, $responseType);
    }
    public function business_review_photos(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("booksy-business-review-photos", $params, $responseType);
    }
    public function business_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("booksy-business-reviews", $params, $responseType);
    }
    public function businesses(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("booksy-businesses", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("booksy-categories", $params, $responseType);
    }
    public function treatment_hints(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("booksy-treatment-hints", $params, $responseType);
    }
    public function treatments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("booksy-treatments", $params, $responseType);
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
