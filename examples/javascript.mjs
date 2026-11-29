import { BooksyClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new BooksyClient({ apiKey });

  const categories = await client.categories({ country: "us" });
  console.log("categories", categories);
  const businesses = await client.businesses({ query: "barber", country: "us", page_size: 10 });
  console.log("businesses", businesses);
