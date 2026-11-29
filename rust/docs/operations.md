# Crawlora Booksy Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `7`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| booksy | `booksy.business` | `booksy-business` | `GET /booksy/business` | `id` (query i64 required)<br>`country` (query String enum{ar, au, br, ca, cl, co, de, es, fr, gb, ie, it, mx, nl, pl, pt, us, za}) | `ApiKeyAuth` | `BooksyBusinessResponse` |  |
| booksy | `booksy.business_review_photos` | `booksy-business-review-photos` | `GET /booksy/business-review-photos` | `id` (query i64 required)<br>`country` (query String enum{ar, au, br, ca, cl, co, de, es, fr, gb, ie, it, mx, nl, pl, pt, us, za})<br>`page` (query i64)<br>`page_size` (query i64) | `ApiKeyAuth` | `BooksyBusinessReviewPhotosResponse` |  |
| booksy | `booksy.business_reviews` | `booksy-business-reviews` | `GET /booksy/business-reviews` | `id` (query i64 required)<br>`country` (query String enum{ar, au, br, ca, cl, co, de, es, fr, gb, ie, it, mx, nl, pl, pt, us, za})<br>`page` (query i64)<br>`page_size` (query i64)<br>`sort` (query String enum{newest, oldest, highest_rated, lowest_rated})<br>`rating` (query String)<br>`staffer_ids` (query String) | `ApiKeyAuth` | `BooksyBusinessReviewsResponse` |  |
| booksy | `booksy.businesses` | `booksy-businesses` | `GET /booksy/businesses` | `country` (query String enum{ar, au, br, ca, cl, co, de, es, fr, gb, ie, it, mx, nl, pl, pt, us, za})<br>`page` (query i64)<br>`page_size` (query i64)<br>`category` (query i64)<br>`treatment` (query i64)<br>`query` (query String)<br>`location_id` (query i64)<br>`location_name` (query String)<br>`sort_order` (query String enum{distance, score, top_rated, by_ids})<br>`gender` (query String enum{M, F, R})<br>`open_now` (query bool)<br>`has_special_offers` (query bool)<br>`has_online_services` (query bool)<br>`accept_booksy_pay` (query bool)<br>`accept_booksy_gift_cards` (query bool)<br>`has_traveling_services` (query bool)<br>`business_ids` (query String) | `ApiKeyAuth` | `BooksyBusinessesResponse` |  |
| booksy | `booksy.categories` | `booksy-categories` | `GET /booksy/categories` | `country` (query String enum{ar, au, br, ca, cl, co, de, es, fr, gb, ie, it, mx, nl, pl, pt, us, za}) | `ApiKeyAuth` | `BooksyCategoriesResponse` |  |
| booksy | `booksy.treatment_hints` | `booksy-treatment-hints` | `GET /booksy/treatment-hints` | `query` (query String required)<br>`country` (query String enum{ar, au, br, ca, cl, co, de, es, fr, gb, ie, it, mx, nl, pl, pt, us, za}) | `ApiKeyAuth` | `BooksyTreatmentHintsResponse` |  |
| booksy | `booksy.treatments` | `booksy-treatments` | `GET /booksy/treatments` | `category` (query i64)<br>`limit` (query i64)<br>`country` (query String enum{ar, au, br, ca, cl, co, de, es, fr, gb, ie, it, mx, nl, pl, pt, us, za}) | `ApiKeyAuth` | `BooksyTreatmentsResponse` |  |
