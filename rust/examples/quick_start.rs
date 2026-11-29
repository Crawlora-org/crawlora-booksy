use crawlora_booksy::{BooksyCategoriesParams, Client, ModelBooksyCategoriesResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .booksy
        .categories(BooksyCategoriesParams {
            country: Some("us".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelBooksyCategoriesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
