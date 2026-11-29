# Booksy API endpoint reference and client usage

This reference lists all 7 public Booksy API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/booksy`, `crawlora-booksy`, and `crawlora-booksy` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Booksy locally; Crawlora is independent from and not endorsed by Booksy or its owners.

The package tracks the public API contract revision `sha256:8a694c31d400d371e9d22b5cb3c44a595e21ec970881d93f6b5cd23f57392c83` bundled with release `0.2.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `booksy`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `business` | `business` | `booksy.business` | `GET /booksy/business` | `id` (query, required), `country` (query, optional; values: `ar`, `au`, `br`, `ca`, `cl`, `co`, `de`, `es`, `fr`, `gb`, `ie`, `it`, `mx`, `nl`, `pl`, `pt`, `us`, `za`) | Get one Booksy business's detail record |
| `businesses` | `businesses` | `booksy.businesses` | `GET /booksy/businesses` | `country` (query, optional; values: `ar`, `au`, `br`, `ca`, `cl`, `co`, `de`, `es`, `fr`, `gb`, `ie`, `it`, `mx`, `nl`, `pl`, `pt`, `us`, `za`), `page` (query, optional), `page_size` (query, optional), `category` (query, optional), `treatment` (query, optional), `query` (query, optional), `location_id` (query, optional), `location_name` (query, optional), `sort_order` (query, optional; values: `distance`, `score`, `top_rated`, `by_ids`), `gender` (query, optional; values: `M`, `F`, `R`), `open_now` (query, optional), `has_special_offers` (query, optional), `has_online_services` (query, optional), `accept_booksy_pay` (query, optional), `accept_booksy_gift_cards` (query, optional), `has_traveling_services` (query, optional), `business_ids` (query, optional) | List and filter Booksy businesses in one market |
| `businessReviewPhotos` | `business_review_photos` | `booksy.business_review_photos` | `GET /booksy/business-review-photos` | `id` (query, required), `country` (query, optional; values: `ar`, `au`, `br`, `ca`, `cl`, `co`, `de`, `es`, `fr`, `gb`, `ie`, `it`, `mx`, `nl`, `pl`, `pt`, `us`, `za`), `page` (query, optional), `page_size` (query, optional) | List the customer photos attached to a Booksy business's reviews |
| `businessReviews` | `business_reviews` | `booksy.business_reviews` | `GET /booksy/business-reviews` | `id` (query, required), `country` (query, optional; values: `ar`, `au`, `br`, `ca`, `cl`, `co`, `de`, `es`, `fr`, `gb`, `ie`, `it`, `mx`, `nl`, `pl`, `pt`, `us`, `za`), `page` (query, optional), `page_size` (query, optional), `sort` (query, optional; values: `newest`, `oldest`, `highest_rated`, `lowest_rated`), `rating` (query, optional), `staffer_ids` (query, optional) | List one Booksy business's reviews |
| `categories` | `categories` | `booksy.categories` | `GET /booksy/categories` | `country` (query, optional; values: `ar`, `au`, `br`, `ca`, `cl`, `co`, `de`, `es`, `fr`, `gb`, `ie`, `it`, `mx`, `nl`, `pl`, `pt`, `us`, `za`) | List Booksy's complete top-level category enum |
| `treatmentHints` | `treatment_hints` | `booksy.treatment_hints` | `GET /booksy/treatment-hints` | `query` (query, required), `country` (query, optional; values: `ar`, `au`, `br`, `ca`, `cl`, `co`, `de`, `es`, `fr`, `gb`, `ie`, `it`, `mx`, `nl`, `pl`, `pt`, `us`, `za`) | Discover Booksy treatment ids for a query |
| `treatments` | `treatments` | `booksy.treatments` | `GET /booksy/treatments` | `category` (query, optional), `limit` (query, optional), `country` (query, optional; values: `ar`, `au`, `br`, `ca`, `cl`, `co`, `de`, `es`, `fr`, `gb`, `ie`, `it`, `mx`, `nl`, `pl`, `pt`, `us`, `za`) | Discover Booksy treatment ids for one category |

## Client forms

- JavaScript: import `BooksyClient` (also exported as `Client`) from `@crawlora-org/booksy`; use `new BooksyClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `BooksyClient` (also exported as `Client`) from `crawlora_booksy`; use `with BooksyClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncBooksyClient`, used with `async with` and `await`.
- Rust: add `crawlora-booksy` with Cargo; import `Client` and the generated operation parameter struct, then call `client.booksy.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-booksy/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
