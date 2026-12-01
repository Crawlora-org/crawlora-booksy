# Crawlora Booksy API client for PHP (`crawlora/booksy`)

This PHP package calls Crawlora's hosted Booksy API at `https://api.crawlora.net/api/v1`. It exposes 7 endpoints covering public business search, categories, services, and reviews. It does not call or scrape Booksy directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-php-pricing)

## Install

```sh
composer require crawlora/booksy
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Booksy\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("booksy-business", ['id' => 1]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 7 API operations.

## Supported Booksy API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-booksy/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/booksy/business` | `booksy-business` | Get one Booksy business's detail record |
| `GET` | `/booksy/business-review-photos` | `booksy-business-review-photos` | List the customer photos attached to a Booksy business's reviews |
| `GET` | `/booksy/business-reviews` | `booksy-business-reviews` | List one Booksy business's reviews |
| `GET` | `/booksy/businesses` | `booksy-businesses` | List and filter Booksy businesses in one market |
| `GET` | `/booksy/categories` | `booksy-categories` | List Booksy's complete top-level category enum |
| `GET` | `/booksy/treatment-hints` | `booksy-treatment-hints` | Discover Booksy treatment ids for a query |
| `GET` | `/booksy/treatments` | `booksy-treatments` | Discover Booksy treatment ids for one category |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-booksy). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-booksy/blob/main/docs/usage.md).
