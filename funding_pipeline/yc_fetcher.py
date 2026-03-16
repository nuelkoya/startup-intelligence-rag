import requests
import pandas as pd

YC_URL = "https://yc-oss.github.io/api/companies/all.json"


def fetch_yc_companies():
    data = requests.get(YC_URL).json()
    df = pd.DataFrame(data)
    return df


def build_base_dataset():
    df = fetch_yc_companies()

    relevant_columns = [
        "name",
        "small_logo_thumb_url",
        "website",
        "all_locations",
        "long_description",
        "industry",
        "launched_at",
    ]

    df_clean = df[relevant_columns].copy()

    # columns to be filled later
    df_clean["funding_round"] = None
    df_clean["funding_amount"] = None
    df_clean["investors"] = None

    return df_clean


