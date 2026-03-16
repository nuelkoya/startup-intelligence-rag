import pandas as pd
import os
from datetime import datetime

def save_csv_with_timestamp(df, prefix="funding_dataset"):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{prefix}_{timestamp}.csv"
    df.to_csv(filename, index=False)
    return filename


def update_master_csv(new_df, master_file="funding_dataset_master.csv"):
    if os.path.exists(master_file):
        master_df = pd.read_csv(master_file)
        combined_df = pd.concat([master_df, new_df], ignore_index=True)
        combined_df = combined_df.drop_duplicates(subset=["company_name", "source_url"])
    else:
        combined_df = new_df
    combined_df.to_csv(master_file, index=False)
    return combined_df