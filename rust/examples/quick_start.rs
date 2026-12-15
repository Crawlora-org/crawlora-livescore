use crawlora_livescore::{Client, LivescoreSportsParams, ModelLivescoreSportsResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.livescore.sports(Default::default()).await?;
    let data: ModelLivescoreSportsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
