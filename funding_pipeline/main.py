import pandas as pd
from extractor import extract_batch
from scrapper import scrape_techcrunch_articles, get_article_text
from utils import save_csv_with_timestamp, update_master_csv
from yc_fetcher import build_base_dataset


BATCH_SIZE = 5

#Build YC base dataset
yc_dataset = build_base_dataset()
yc_dataset.to_csv("startup_dataset_base.csv", index=False)



articles = scrape_techcrunch_articles(pages=10)
print(f"Found {len(articles)} articles")

all_events = []
for i in range(0, len(articles), BATCH_SIZE):
    batch_links = articles[i:i+BATCH_SIZE]
    batch_text = [get_article_text(url) for url in batch_links]
    events = extract_batch(batch_links, batch_text)
    all_events.extend(events)

#Save individual CSV with timestamp
df = pd.DataFrame([event.model_dump() for event in all_events])
timestamped_file = save_csv_with_timestamp(df)
print(f"Saved batch CSV: {timestamped_file}")

#Update master CSV
master_df = update_master_csv(df)
print(f"Master CSV updated: {len(master_df)} total rows")

