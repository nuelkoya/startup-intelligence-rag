import pandas as pd
import time
from process.extractor import extract_batch
from fetch.techcrunch_scrapper import scrape_techcrunch_articles, get_article_text
from utils import save_csv_with_timestamp, update_tc_csv
from fetch.yc_fetcher import build_base_dataset
from process.companies_builder import build_companies



BATCH_SIZE = 5
WAIT_SECONDS = 25

#Build YC base dataset
def run_pipeline():
    yc_dataset = build_base_dataset()
    yc_dataset.to_csv("yc_dataset.csv", index=False)

    articles = scrape_techcrunch_articles(pages=10)
    print(f"Found {len(articles)} articles")

    all_events = []
    for i in range(0, len(articles), BATCH_SIZE):
        batch_links = articles[i:i+BATCH_SIZE]
        batch_text = [get_article_text(url) for url in batch_links]
        events = extract_batch(batch_links, batch_text)
        all_events.extend(events)
        print(f"Sleeping for {WAIT_SECONDS} seconds to respect API rate limit...")
        time.sleep(WAIT_SECONDS)
        #break


    print(all_events[0])
    if all_events:
        df = pd.DataFrame([e.model_dump() for e in all_events])
        timestamped_file = save_csv_with_timestamp(df)
        print(f"Saved batch CSV: {timestamped_file}")
        tc_dataset = update_tc_csv(df)
        print(f"Master CSV updated: {len(tc_dataset)} total rows")
        companies_df = build_companies(yc_dataset, tc_dataset)
        companies_df.to_csv("all_companies.csv", index=False)
    else:
        print("No funding events extracted.")



if __name__ == "__main__":
    run_pipeline()

