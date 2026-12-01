# Booksy clients for Crawlora

Official Crawlora client packages for the hosted Booksy API. Access 7 API endpoints covering public business search, categories, services, and reviews from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Booksy locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Booksy or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/booksy`](javascript/README.md)
- Python: [`crawlora-booksy`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-booksy`](go.mod)
- Ruby: [`crawlora-booksy`](ruby/README.md)
- Java: [`net.crawlora:crawlora-booksy:0.3.0`](java/README.md)
- PHP: [`crawlora/booksy`](php/README.md)
- Rust: [`crawlora-booksy`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=booksy-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 7 selected public Booksy API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/booksy/business` | `booksy-business` | Get one Booksy business's detail record |
| `GET` | `/booksy/business-review-photos` | `booksy-business-review-photos` | List the customer photos attached to a Booksy business's reviews |
| `GET` | `/booksy/business-reviews` | `booksy-business-reviews` | List one Booksy business's reviews |
| `GET` | `/booksy/businesses` | `booksy-businesses` | List and filter Booksy businesses in one market |
| `GET` | `/booksy/categories` | `booksy-categories` | List Booksy's complete top-level category enum |
| `GET` | `/booksy/treatment-hints` | `booksy-treatment-hints` | Discover Booksy treatment ids for a query |
| `GET` | `/booksy/treatments` | `booksy-treatments` | Discover Booksy treatment ids for one category |

## License

MIT. See [LICENSE](LICENSE).
