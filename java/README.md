# Crawlora Booksy API client for Java

The official Java client for Crawlora's hosted Booksy API. It exposes 7 endpoints covering public business search, categories, services, and reviews. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-booksy</artifactId>
  <version>0.3.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-java-console) to get an API key.

```java
import net.crawlora.booksy.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.business(Map.ofEntries(Map.entry("id", 1)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Booksy API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-booksy/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/booksy/business` | `booksy-business` | Get one Booksy business's detail record |
| `GET` | `/booksy/business-review-photos` | `booksy-business-review-photos` | List the customer photos attached to a Booksy business's reviews |
| `GET` | `/booksy/business-reviews` | `booksy-business-reviews` | List one Booksy business's reviews |
| `GET` | `/booksy/businesses` | `booksy-businesses` | List and filter Booksy businesses in one market |
| `GET` | `/booksy/categories` | `booksy-categories` | List Booksy's complete top-level category enum |
| `GET` | `/booksy/treatment-hints` | `booksy-treatment-hints` | Discover Booksy treatment ids for a query |
| `GET` | `/booksy/treatments` | `booksy-treatments` | Discover Booksy treatment ids for one category |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-booksy)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-java-api-docs)
