import { BooksyClient } from "../src/index.js";

const client = new BooksyClient({ apiKey: "test-key" });
void client.business({"id": 1});
void client.request("booksy-business", {"id": 1});
const streamResponse: Promise<Response> = client.request("booksy-business", {"id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("booksy-business", {"id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.business({"id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("booksy-business", {"id": 1, "country": "ar"}, { responseType: "text" });
const rawText: Promise<string> = client.request("booksy-business", {"id": 1}, { responseType: "text" });
void rawText;


void client.businesses();
void client.request("booksy-businesses");
// @ts-expect-error The selected operation requires its documented params.
void client.business();
