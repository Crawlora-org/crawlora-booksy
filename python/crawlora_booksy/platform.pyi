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
    'msg': NotRequired[Any],
}, total=False)

ModelBooksyTreatmentsResponseDoc = TypedDict('ModelBooksyTreatmentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBooksyTreatmentsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBooksyTreatmentsResponse = TypedDict('ModelBooksyTreatmentsResponse', {
    'category': NotRequired[int],
    'count': NotRequired[int],
    'country': NotRequired[str],
    'limit': NotRequired[int],
    'treatments': NotRequired[list[ModelBooksyTreatmentRecord]],
    'truncated': NotRequired[bool],
}, total=False)

ModelBooksyTreatmentRecord = TypedDict('ModelBooksyTreatmentRecord', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelBooksyTreatmentHintsResponseDoc = TypedDict('ModelBooksyTreatmentHintsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBooksyTreatmentHintsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBooksyTreatmentHintsResponse = TypedDict('ModelBooksyTreatmentHintsResponse', {
    'business_count': NotRequired[int],
    'category_suggestion_count': NotRequired[int],
    'country': NotRequired[str],
    'query': NotRequired[str],
    'query_driven': NotRequired[bool],
    'suggestions': NotRequired[list[ModelBooksySuggestion]],
    'treatment_count': NotRequired[int],
}, total=False)

ModelBooksySuggestion = TypedDict('ModelBooksySuggestion', {
    'business': NotRequired[ModelBooksySuggestedBusiness],
    'label': NotRequired[str],
    'object_type': NotRequired[str],
    'treatment': NotRequired[ModelBooksyTreatment],
}, total=False)

ModelBooksyTreatment = TypedDict('ModelBooksyTreatment', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelBooksySuggestedBusiness = TypedDict('ModelBooksySuggestedBusiness', {
    'address': NotRequired[str],
    'id': NotRequired[int],
    'is_b_listing': NotRequired[bool],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBooksyCategoriesResponseDoc = TypedDict('ModelBooksyCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBooksyCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBooksyCategoriesResponse = TypedDict('ModelBooksyCategoriesResponse', {
    'categories': NotRequired[list[ModelBooksyCategory]],
    'country': NotRequired[str],
}, total=False)

ModelBooksyCategory = TypedDict('ModelBooksyCategory', {
    'icon': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelBooksyBusinessesResponseDoc = TypedDict('ModelBooksyBusinessesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBooksyBusinessesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBooksyBusinessesResponse = TypedDict('ModelBooksyBusinessesResponse', {
    'applied_treatment_id': NotRequired[int],
    'businesses': NotRequired[list[ModelBooksyBusinessSummary]],
    'category_id': NotRequired[int],
    'country': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'has_next_page': NotRequired[bool],
    'location': NotRequired[ModelBooksyLocationDetails],
    'location_id': NotRequired[int],
    'location_name': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'promoted_labels': NotRequired[ModelBooksyPromotedLabels],
    'query': NotRequired[str],
    'total': NotRequired[int],
    'total_capped': NotRequired[bool],
    'treatment_id': NotRequired[int],
}, total=False)

ModelBooksyPromotedLabels = TypedDict('ModelBooksyPromotedLabels', {
    'promoted_hint': NotRequired[str],
    'promoted_label': NotRequired[str],
    'recommended_hint': NotRequired[str],
    'recommended_label': NotRequired[str],
}, total=False)

ModelBooksyLocationDetails = TypedDict('ModelBooksyLocationDetails', {
    'businesses_count': NotRequired[int],
    'child_ids': NotRequired[list[int]],
    'full_name': NotRequired[str],
    'id': NotRequired[int],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'parent_ids': NotRequired[list[int]],
    'slug': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelBooksyBusinessSummary = TypedDict('ModelBooksyBusinessSummary', {
    'accept_booksy_gift_cards': NotRequired[bool],
    'accept_booksy_pay': NotRequired[bool],
    'best_of_booksy_badge': NotRequired[str],
    'contact_name': NotRequired[str],
    'cover_image': NotRequired[str],
    'cover_images': NotRequired[list[ModelBooksyListingImage]],
    'distance': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'has_online_services': NotRequired[bool],
    'has_online_vouchers': NotRequired[bool],
    'id': NotRequired[int],
    'is_recommended': NotRequired[bool],
    'location': NotRequired[ModelBooksyBusinessLocation],
    'logo_image': NotRequired[str],
    'logo_images': NotRequired[list[str]],
    'low_availability': NotRequired[bool],
    'max_discount_rate': NotRequired[int],
    'name': NotRequired[str],
    'primary_category': NotRequired[int],
    'promoted': NotRequired[bool],
    'reviews_count': NotRequired[int],
    'reviews_rank': NotRequired[float],
    'reviews_stars': NotRequired[int],
    'score': NotRequired[float],
    'staff': NotRequired[dict[str, Any]],
    'staffers': NotRequired[dict[str, Any]],
}, total=False)

ModelBooksyBusinessLocation = TypedDict('ModelBooksyBusinessLocation', {
    'address': NotRequired[str],
    'city': NotRequired[str],
    'coordinates': NotRequired[ModelBooksyCoordinates],
}, total=False)

ModelBooksyCoordinates = TypedDict('ModelBooksyCoordinates', {
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

ModelBooksyListingImage = TypedDict('ModelBooksyListingImage', {
    'height': NotRequired[int],
    'order': NotRequired[int],
    'url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelBooksyBusinessReviewsResponseDoc = TypedDict('ModelBooksyBusinessReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBooksyBusinessReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBooksyBusinessReviewsResponse = TypedDict('ModelBooksyBusinessReviewsResponse', {
    'business': NotRequired[ModelBooksyReviewBusiness],
    'business_id': NotRequired[int],
    'country': NotRequired[str],
    'filtered_count': NotRequired[int],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'rating': NotRequired[str],
    'rating_counts': NotRequired[ModelBooksyReviewRankCounts],
    'reviews': NotRequired[list[ModelBooksyBusinessReview]],
    'reviews_count': NotRequired[int],
    'reviews_rank': NotRequired[float],
    'reviews_stars': NotRequired[int],
    'sort': NotRequired[Literal['newest', 'oldest', 'highest_rated', 'lowest_rated']],
    'staffer_ids': NotRequired[str],
}, total=False)

ModelBooksyBusinessReview = TypedDict('ModelBooksyBusinessReview', {
    'anonymized': NotRequired[bool],
    'appointment_date': NotRequired[str],
    'business_id': NotRequired[int],
    'created': NotRequired[str],
    'feedback': NotRequired[ModelBooksyReviewFeedback],
    'id': NotRequired[int],
    'photos': NotRequired[list[ModelBooksyReviewPhotoRef]],
    'rating': NotRequired[int],
    'reply_content': NotRequired[str],
    'reply_updated': NotRequired[str],
    'services': NotRequired[list[ModelBooksyReviewService]],
    'source': NotRequired[str],
    'staff': NotRequired[list[ModelBooksyReviewStaffer]],
    'text': NotRequired[str],
    'title': NotRequired[str],
    'updated': NotRequired[str],
    'user': NotRequired[ModelBooksyReviewUser],
    'verified': NotRequired[bool],
}, total=False)

ModelBooksyReviewUser = TypedDict('ModelBooksyReviewUser', {
    'avatar': NotRequired[str],
    'first_name': NotRequired[str],
    'id': NotRequired[int],
    'last_name': NotRequired[str],
}, total=False)

ModelBooksyReviewStaffer = TypedDict('ModelBooksyReviewStaffer', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelBooksyReviewService = TypedDict('ModelBooksyReviewService', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'service_variant_id': NotRequired[int],
    'treatment_id': NotRequired[int],
}, total=False)

ModelBooksyReviewPhotoRef = TypedDict('ModelBooksyReviewPhotoRef', {
    'id': NotRequired[int],
    'published': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBooksyReviewFeedback = TypedDict('ModelBooksyReviewFeedback', {
    'inappropriate': NotRequired[int],
    'no': NotRequired[int],
    'yes': NotRequired[int],
}, total=False)

ModelBooksyReviewRankCounts = TypedDict('ModelBooksyReviewRankCounts', {
    '1': NotRequired[int],
    '2': NotRequired[int],
    '3': NotRequired[int],
    '4': NotRequired[int],
    '5': NotRequired[int],
}, total=False)

ModelBooksyReviewBusiness = TypedDict('ModelBooksyReviewBusiness', {
    'full_address': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'reviews_count': NotRequired[int],
    'reviews_stars': NotRequired[int],
    'thumbnail_photo': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBooksyBusinessReviewPhotosResponseDoc = TypedDict('ModelBooksyBusinessReviewPhotosResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBooksyBusinessReviewPhotosResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBooksyBusinessReviewPhotosResponse = TypedDict('ModelBooksyBusinessReviewPhotosResponse', {
    'business_id': NotRequired[int],
    'country': NotRequired[str],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'photos': NotRequired[list[ModelBooksyReviewPhoto]],
    'total': NotRequired[int],
}, total=False)

ModelBooksyReviewPhoto = TypedDict('ModelBooksyReviewPhoto', {
    'id': NotRequired[int],
    'review': NotRequired[ModelBooksyReviewPhotoReview],
    'url': NotRequired[str],
}, total=False)

ModelBooksyReviewPhotoReview = TypedDict('ModelBooksyReviewPhotoReview', {
    'created': NotRequired[str],
    'id': NotRequired[int],
    'rating': NotRequired[int],
    'services': NotRequired[list[ModelBooksyReviewService]],
    'staff': NotRequired[list[ModelBooksyReviewStaffer]],
    'text': NotRequired[str],
    'user': NotRequired[ModelBooksyReviewUser],
    'verified': NotRequired[bool],
}, total=False)

ModelBooksyBusinessResponseDoc = TypedDict('ModelBooksyBusinessResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBooksyBusinessResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBooksyBusinessResponse = TypedDict('ModelBooksyBusinessResponse', {
    'business': NotRequired[ModelBooksyBusinessDetail],
    'country': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'legal_footer_visible': NotRequired[bool],
}, total=False)

ModelBooksyBusinessDetail = TypedDict('ModelBooksyBusinessDetail', {
    'accept_booksy_gift_cards': NotRequired[bool],
    'accept_booksy_pay': NotRequired[bool],
    'amenities': NotRequired[list[ModelBooksyAmenity]],
    'best_of_booksy_badge': NotRequired[str],
    'booking_mode': NotRequired[str],
    'booking_policy': NotRequired[str],
    'categories': NotRequired[list[ModelBooksyBusinessCategory]],
    'contact_name': NotRequired[str],
    'credit_cards': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'facebook_link': NotRequired[str],
    'has_online_services': NotRequired[bool],
    'has_online_vouchers': NotRequired[bool],
    'hidden_on_web': NotRequired[bool],
    'id': NotRequired[int],
    'instagram_link': NotRequired[str],
    'is_b_listing': NotRequired[bool],
    'is_recommended': NotRequired[bool],
    'location': NotRequired[ModelBooksyBusinessLocation],
    'name': NotRequired[str],
    'new_on_marketplace': NotRequired[bool],
    'noindex': NotRequired[bool],
    'open_hours': NotRequired[list[ModelBooksyOpenHour]],
    'opening_hours_note': NotRequired[str],
    'photo': NotRequired[str],
    'pricing_level': NotRequired[str],
    'primary_category': NotRequired[int],
    'profile_type': NotRequired[str],
    'promoted': NotRequired[bool],
    'promoted_labels': NotRequired[ModelBooksyPromotedLabels],
    'regions': NotRequired[list[ModelBooksyRegion]],
    'reviews_count': NotRequired[int],
    'reviews_rank': NotRequired[float],
    'reviews_stars': NotRequired[int],
    'score': NotRequired[float],
    'service_categories': NotRequired[list[ModelBooksyServiceCategory]],
    'slug': NotRequired[str],
    'staff': NotRequired[dict[str, Any]],
    'staffers': NotRequired[dict[str, Any]],
    'subdomain': NotRequired[str],
    'thumbnail_photo': NotRequired[str],
    'top_services': NotRequired[list[ModelBooksyBusinessService]],
    'url': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

ModelBooksyBusinessService = TypedDict('ModelBooksyBusinessService', {
    'category_name': NotRequired[str],
    'description': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'online_service': NotRequired[bool],
    'price': NotRequired[float],
    'service_price': NotRequired[str],
    'traveling_service': NotRequired[bool],
    'treatment_id': NotRequired[int],
    'treatment_name': NotRequired[str],
    'variants': NotRequired[list[ModelBooksyServiceVariant]],
}, total=False)

ModelBooksyServiceVariant = TypedDict('ModelBooksyServiceVariant', {
    'duration': NotRequired[int],
    'id': NotRequired[int],
    'price': NotRequired[float],
    'service_price': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelBooksyServiceCategory = TypedDict('ModelBooksyServiceCategory', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'order': NotRequired[int],
    'services': NotRequired[list[ModelBooksyBusinessService]],
}, total=False)

ModelBooksyRegion = TypedDict('ModelBooksyRegion', {
    'full_name': NotRequired[str],
    'id': NotRequired[int],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelBooksyOpenHour = TypedDict('ModelBooksyOpenHour', {
    'day_of_week': NotRequired[int],
    'open_from': NotRequired[str],
    'open_till': NotRequired[str],
}, total=False)

ModelBooksyBusinessCategory = TypedDict('ModelBooksyBusinessCategory', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'plural_name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelBooksyAmenity = TypedDict('ModelBooksyAmenity', {
    'key': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

BooksyBusinessResponse = ModelBooksyBusinessResponseDoc
BooksyBusinessParams = TypedDict('BooksyBusinessParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyBusinessReviewPhotosResponse = ModelBooksyBusinessReviewPhotosResponseDoc
BooksyBusinessReviewPhotosParams = TypedDict('BooksyBusinessReviewPhotosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

BooksyBusinessReviewsResponse = ModelBooksyBusinessReviewsResponseDoc
BooksyBusinessReviewsParams = TypedDict('BooksyBusinessReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['newest', 'oldest', 'highest_rated', 'lowest_rated']],
    'rating': NotRequired[str],
    'staffer_ids': NotRequired[str],
}, total=False)

BooksyBusinessesResponse = ModelBooksyBusinessesResponseDoc
BooksyBusinessesParams = TypedDict('BooksyBusinessesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category': NotRequired[int],
    'treatment': NotRequired[int],
    'query': NotRequired[str],
    'location_id': NotRequired[int],
    'location_name': NotRequired[str],
    'sort_order': NotRequired[Literal['distance', 'score', 'top_rated', 'by_ids']],
    'gender': NotRequired[Literal['M', 'F', 'R']],
    'open_now': NotRequired[bool],
    'has_special_offers': NotRequired[bool],
    'has_online_services': NotRequired[bool],
    'accept_booksy_pay': NotRequired[bool],
    'accept_booksy_gift_cards': NotRequired[bool],
    'has_traveling_services': NotRequired[bool],
    'business_ids': NotRequired[str],
}, total=False)

BooksyCategoriesResponse = ModelBooksyCategoriesResponseDoc
BooksyCategoriesParams = TypedDict('BooksyCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyTreatmentHintsResponse = ModelBooksyTreatmentHintsResponseDoc
BooksyTreatmentHintsParams = TypedDict('BooksyTreatmentHintsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyTreatmentsResponse = ModelBooksyTreatmentsResponseDoc
BooksyTreatmentsParams = TypedDict('BooksyTreatmentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[int],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

class BooksyGroup:
    @overload
    def business(self, **params: Unpack[BooksyBusinessStreamParams]) -> BinaryIO: ...
    @overload
    def business(self, **params: Unpack[BooksyBusinessTextResponseParams]) -> str: ...
    @overload
    def business(self, **params: Unpack[BooksyBusinessDefaultParams]) -> BooksyBusinessResponse: ...
    @overload
    def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosStreamParams]) -> BinaryIO: ...
    @overload
    def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosTextResponseParams]) -> str: ...
    @overload
    def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosDefaultParams]) -> BooksyBusinessReviewPhotosResponse: ...
    @overload
    def business_reviews(self, **params: Unpack[BooksyBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def business_reviews(self, **params: Unpack[BooksyBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    def business_reviews(self, **params: Unpack[BooksyBusinessReviewsDefaultParams]) -> BooksyBusinessReviewsResponse: ...
    @overload
    def businesses(self, **params: Unpack[BooksyBusinessesStreamParams]) -> BinaryIO: ...
    @overload
    def businesses(self, **params: Unpack[BooksyBusinessesTextResponseParams]) -> str: ...
    @overload
    def businesses(self, **params: Unpack[BooksyBusinessesDefaultParams]) -> BooksyBusinessesResponse: ...
    @overload
    def categories(self, **params: Unpack[BooksyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[BooksyCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[BooksyCategoriesDefaultParams]) -> BooksyCategoriesResponse: ...
    @overload
    def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsStreamParams]) -> BinaryIO: ...
    @overload
    def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsTextResponseParams]) -> str: ...
    @overload
    def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsDefaultParams]) -> BooksyTreatmentHintsResponse: ...
    @overload
    def treatments(self, **params: Unpack[BooksyTreatmentsStreamParams]) -> BinaryIO: ...
    @overload
    def treatments(self, **params: Unpack[BooksyTreatmentsTextResponseParams]) -> str: ...
    @overload
    def treatments(self, **params: Unpack[BooksyTreatmentsDefaultParams]) -> BooksyTreatmentsResponse: ...

OperationId = Literal[
    'booksy-business',
    'booksy-business-review-photos',
    'booksy-business-reviews',
    'booksy-businesses',
    'booksy-categories',
    'booksy-treatment-hints',
    'booksy-treatments',
]

class CrawloraClient:
    booksy: BooksyGroup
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
        operation_id: Literal['booksy-business'],
        params: BooksyBusinessParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyBusinessResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['booksy-business-review-photos'],
        params: BooksyBusinessReviewPhotosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyBusinessReviewPhotosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['booksy-business-reviews'],
        params: BooksyBusinessReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyBusinessReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['booksy-businesses'],
        params: BooksyBusinessesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyBusinessesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['booksy-categories'],
        params: BooksyCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['booksy-treatment-hints'],
        params: BooksyTreatmentHintsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyTreatmentHintsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['booksy-treatments'],
        params: BooksyTreatmentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyTreatmentsResponse: ...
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
        operation_id: Literal['booksy-business'],
        params: BooksyBusinessParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyBusinessResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['booksy-business-review-photos'],
        params: BooksyBusinessReviewPhotosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyBusinessReviewPhotosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['booksy-business-reviews'],
        params: BooksyBusinessReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyBusinessReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['booksy-businesses'],
        params: BooksyBusinessesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyBusinessesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['booksy-categories'],
        params: BooksyCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['booksy-treatment-hints'],
        params: BooksyTreatmentHintsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyTreatmentHintsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['booksy-treatments'],
        params: BooksyTreatmentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BooksyTreatmentsResponse: ...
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

class BooksyClient(CrawloraClient):
    def __enter__(self) -> BooksyClient: ...
    @overload
    def business(self, **params: Unpack[BooksyBusinessStreamParams]) -> BinaryIO: ...
    @overload
    def business(self, **params: Unpack[BooksyBusinessTextResponseParams]) -> str: ...
    @overload
    def business(self, **params: Unpack[BooksyBusinessDefaultParams]) -> BooksyBusinessResponse: ...
    @overload
    def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosStreamParams]) -> BinaryIO: ...
    @overload
    def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosTextResponseParams]) -> str: ...
    @overload
    def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosDefaultParams]) -> BooksyBusinessReviewPhotosResponse: ...
    @overload
    def business_reviews(self, **params: Unpack[BooksyBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def business_reviews(self, **params: Unpack[BooksyBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    def business_reviews(self, **params: Unpack[BooksyBusinessReviewsDefaultParams]) -> BooksyBusinessReviewsResponse: ...
    @overload
    def businesses(self, **params: Unpack[BooksyBusinessesStreamParams]) -> BinaryIO: ...
    @overload
    def businesses(self, **params: Unpack[BooksyBusinessesTextResponseParams]) -> str: ...
    @overload
    def businesses(self, **params: Unpack[BooksyBusinessesDefaultParams]) -> BooksyBusinessesResponse: ...
    @overload
    def categories(self, **params: Unpack[BooksyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[BooksyCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[BooksyCategoriesDefaultParams]) -> BooksyCategoriesResponse: ...
    @overload
    def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsStreamParams]) -> BinaryIO: ...
    @overload
    def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsTextResponseParams]) -> str: ...
    @overload
    def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsDefaultParams]) -> BooksyTreatmentHintsResponse: ...
    @overload
    def treatments(self, **params: Unpack[BooksyTreatmentsStreamParams]) -> BinaryIO: ...
    @overload
    def treatments(self, **params: Unpack[BooksyTreatmentsTextResponseParams]) -> str: ...
    @overload
    def treatments(self, **params: Unpack[BooksyTreatmentsDefaultParams]) -> BooksyTreatmentsResponse: ...

class AsyncBooksyClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncBooksyClient: ...
    booksy: _AsyncBooksyGroup
    @overload
    async def business(self, **params: Unpack[BooksyBusinessStreamParams]) -> BinaryIO: ...
    @overload
    async def business(self, **params: Unpack[BooksyBusinessTextResponseParams]) -> str: ...
    @overload
    async def business(self, **params: Unpack[BooksyBusinessDefaultParams]) -> BooksyBusinessResponse: ...
    @overload
    async def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosStreamParams]) -> BinaryIO: ...
    @overload
    async def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosTextResponseParams]) -> str: ...
    @overload
    async def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosDefaultParams]) -> BooksyBusinessReviewPhotosResponse: ...
    @overload
    async def business_reviews(self, **params: Unpack[BooksyBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def business_reviews(self, **params: Unpack[BooksyBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    async def business_reviews(self, **params: Unpack[BooksyBusinessReviewsDefaultParams]) -> BooksyBusinessReviewsResponse: ...
    @overload
    async def businesses(self, **params: Unpack[BooksyBusinessesStreamParams]) -> BinaryIO: ...
    @overload
    async def businesses(self, **params: Unpack[BooksyBusinessesTextResponseParams]) -> str: ...
    @overload
    async def businesses(self, **params: Unpack[BooksyBusinessesDefaultParams]) -> BooksyBusinessesResponse: ...
    @overload
    async def categories(self, **params: Unpack[BooksyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[BooksyCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[BooksyCategoriesDefaultParams]) -> BooksyCategoriesResponse: ...
    @overload
    async def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsStreamParams]) -> BinaryIO: ...
    @overload
    async def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsTextResponseParams]) -> str: ...
    @overload
    async def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsDefaultParams]) -> BooksyTreatmentHintsResponse: ...
    @overload
    async def treatments(self, **params: Unpack[BooksyTreatmentsStreamParams]) -> BinaryIO: ...
    @overload
    async def treatments(self, **params: Unpack[BooksyTreatmentsTextResponseParams]) -> str: ...
    @overload
    async def treatments(self, **params: Unpack[BooksyTreatmentsDefaultParams]) -> BooksyTreatmentsResponse: ...

class _AsyncBooksyGroup:
    @overload
    async def business(self, **params: Unpack[BooksyBusinessStreamParams]) -> BinaryIO: ...
    @overload
    async def business(self, **params: Unpack[BooksyBusinessTextResponseParams]) -> str: ...
    @overload
    async def business(self, **params: Unpack[BooksyBusinessDefaultParams]) -> BooksyBusinessResponse: ...
    @overload
    async def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosStreamParams]) -> BinaryIO: ...
    @overload
    async def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosTextResponseParams]) -> str: ...
    @overload
    async def business_review_photos(self, **params: Unpack[BooksyBusinessReviewPhotosDefaultParams]) -> BooksyBusinessReviewPhotosResponse: ...
    @overload
    async def business_reviews(self, **params: Unpack[BooksyBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def business_reviews(self, **params: Unpack[BooksyBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    async def business_reviews(self, **params: Unpack[BooksyBusinessReviewsDefaultParams]) -> BooksyBusinessReviewsResponse: ...
    @overload
    async def businesses(self, **params: Unpack[BooksyBusinessesStreamParams]) -> BinaryIO: ...
    @overload
    async def businesses(self, **params: Unpack[BooksyBusinessesTextResponseParams]) -> str: ...
    @overload
    async def businesses(self, **params: Unpack[BooksyBusinessesDefaultParams]) -> BooksyBusinessesResponse: ...
    @overload
    async def categories(self, **params: Unpack[BooksyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[BooksyCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[BooksyCategoriesDefaultParams]) -> BooksyCategoriesResponse: ...
    @overload
    async def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsStreamParams]) -> BinaryIO: ...
    @overload
    async def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsTextResponseParams]) -> str: ...
    @overload
    async def treatment_hints(self, **params: Unpack[BooksyTreatmentHintsDefaultParams]) -> BooksyTreatmentHintsResponse: ...
    @overload
    async def treatments(self, **params: Unpack[BooksyTreatmentsStreamParams]) -> BinaryIO: ...
    @overload
    async def treatments(self, **params: Unpack[BooksyTreatmentsTextResponseParams]) -> str: ...
    @overload
    async def treatments(self, **params: Unpack[BooksyTreatmentsDefaultParams]) -> BooksyTreatmentsResponse: ...

BooksyBusinessDefaultParams = TypedDict('BooksyBusinessDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyBusinessTextResponseParams = TypedDict('BooksyBusinessTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyBusinessStreamParams = TypedDict('BooksyBusinessStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyBusinessReviewPhotosDefaultParams = TypedDict('BooksyBusinessReviewPhotosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

BooksyBusinessReviewPhotosTextResponseParams = TypedDict('BooksyBusinessReviewPhotosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

BooksyBusinessReviewPhotosStreamParams = TypedDict('BooksyBusinessReviewPhotosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

BooksyBusinessReviewsDefaultParams = TypedDict('BooksyBusinessReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['newest', 'oldest', 'highest_rated', 'lowest_rated']],
    'rating': NotRequired[str],
    'staffer_ids': NotRequired[str],
}, total=False)

BooksyBusinessReviewsTextResponseParams = TypedDict('BooksyBusinessReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['newest', 'oldest', 'highest_rated', 'lowest_rated']],
    'rating': NotRequired[str],
    'staffer_ids': NotRequired[str],
}, total=False)

BooksyBusinessReviewsStreamParams = TypedDict('BooksyBusinessReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['newest', 'oldest', 'highest_rated', 'lowest_rated']],
    'rating': NotRequired[str],
    'staffer_ids': NotRequired[str],
}, total=False)

BooksyBusinessesDefaultParams = TypedDict('BooksyBusinessesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category': NotRequired[int],
    'treatment': NotRequired[int],
    'query': NotRequired[str],
    'location_id': NotRequired[int],
    'location_name': NotRequired[str],
    'sort_order': NotRequired[Literal['distance', 'score', 'top_rated', 'by_ids']],
    'gender': NotRequired[Literal['M', 'F', 'R']],
    'open_now': NotRequired[bool],
    'has_special_offers': NotRequired[bool],
    'has_online_services': NotRequired[bool],
    'accept_booksy_pay': NotRequired[bool],
    'accept_booksy_gift_cards': NotRequired[bool],
    'has_traveling_services': NotRequired[bool],
    'business_ids': NotRequired[str],
}, total=False)

BooksyBusinessesTextResponseParams = TypedDict('BooksyBusinessesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category': NotRequired[int],
    'treatment': NotRequired[int],
    'query': NotRequired[str],
    'location_id': NotRequired[int],
    'location_name': NotRequired[str],
    'sort_order': NotRequired[Literal['distance', 'score', 'top_rated', 'by_ids']],
    'gender': NotRequired[Literal['M', 'F', 'R']],
    'open_now': NotRequired[bool],
    'has_special_offers': NotRequired[bool],
    'has_online_services': NotRequired[bool],
    'accept_booksy_pay': NotRequired[bool],
    'accept_booksy_gift_cards': NotRequired[bool],
    'has_traveling_services': NotRequired[bool],
    'business_ids': NotRequired[str],
}, total=False)

BooksyBusinessesStreamParams = TypedDict('BooksyBusinessesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'category': NotRequired[int],
    'treatment': NotRequired[int],
    'query': NotRequired[str],
    'location_id': NotRequired[int],
    'location_name': NotRequired[str],
    'sort_order': NotRequired[Literal['distance', 'score', 'top_rated', 'by_ids']],
    'gender': NotRequired[Literal['M', 'F', 'R']],
    'open_now': NotRequired[bool],
    'has_special_offers': NotRequired[bool],
    'has_online_services': NotRequired[bool],
    'accept_booksy_pay': NotRequired[bool],
    'accept_booksy_gift_cards': NotRequired[bool],
    'has_traveling_services': NotRequired[bool],
    'business_ids': NotRequired[str],
}, total=False)

BooksyCategoriesDefaultParams = TypedDict('BooksyCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyCategoriesTextResponseParams = TypedDict('BooksyCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyCategoriesStreamParams = TypedDict('BooksyCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyTreatmentHintsDefaultParams = TypedDict('BooksyTreatmentHintsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyTreatmentHintsTextResponseParams = TypedDict('BooksyTreatmentHintsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyTreatmentHintsStreamParams = TypedDict('BooksyTreatmentHintsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyTreatmentsDefaultParams = TypedDict('BooksyTreatmentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[int],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyTreatmentsTextResponseParams = TypedDict('BooksyTreatmentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[int],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)

BooksyTreatmentsStreamParams = TypedDict('BooksyTreatmentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[int],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['ar', 'au', 'br', 'ca', 'cl', 'co', 'de', 'es', 'fr', 'gb', 'ie', 'it', 'mx', 'nl', 'pl', 'pt', 'us', 'za']],
}, total=False)
