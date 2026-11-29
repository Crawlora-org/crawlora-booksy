import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class BooksyClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-booksy-js/0.2.0" });
    this["business"] = (...args) => this.request("booksy-business", ...args);
    this["businessReviewPhotos"] = (...args) => this.request("booksy-business-review-photos", ...args);
    this["businessReviews"] = (...args) => this.request("booksy-business-reviews", ...args);
    this["businesses"] = (...args) => this.request("booksy-businesses", ...args);
    this["categories"] = (...args) => this.request("booksy-categories", ...args);
    this["treatmentHints"] = (...args) => this.request("booksy-treatment-hints", ...args);
    this["treatments"] = (...args) => this.request("booksy-treatments", ...args);
  }
}

export { BooksyClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.2.0";
export default BooksyClient;
