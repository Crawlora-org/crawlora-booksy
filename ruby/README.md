# Crawlora Booksy API client for Ruby (`crawlora-booksy`)

This Ruby gem calls Crawlora's hosted Booksy API at `https://api.crawlora.net/api/v1`. It exposes 7 endpoints covering public business search, categories, services, and reviews; it does not call or scrape Booksy directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-ruby-pricing)

## Install

```ruby
gem "crawlora-booksy"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/booksy"

client = Crawlora::Booksy::Client.new
result = client.request("booksy-business", JSON.parse("{\"id\": 1}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 7 API operations.

```ruby
client = Crawlora::Booksy::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Booksy API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-booksy/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/booksy/business` | `booksy-business` | Get one Booksy business's detail record |
| `GET` | `/booksy/business-review-photos` | `booksy-business-review-photos` | List the customer photos attached to a Booksy business's reviews |
| `GET` | `/booksy/business-reviews` | `booksy-business-reviews` | List one Booksy business's reviews |
| `GET` | `/booksy/businesses` | `booksy-businesses` | List and filter Booksy businesses in one market |
| `GET` | `/booksy/categories` | `booksy-categories` | List Booksy's complete top-level category enum |
| `GET` | `/booksy/treatment-hints` | `booksy-treatment-hints` | Discover Booksy treatment ids for a query |
| `GET` | `/booksy/treatments` | `booksy-treatments` | Discover Booksy treatment ids for one category |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-booksy) for account setup, the API operation reference, and release history.
