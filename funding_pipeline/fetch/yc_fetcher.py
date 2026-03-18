import requests
import pandas as pd

YC_URL = "https://yc-oss.github.io/api/companies/all.json"


def fetch_yc_companies():
    data = requests.get(YC_URL).json()
    df = pd.DataFrame(data)
    return df


def build_base_dataset():
    yc_df = fetch_yc_companies()

    yc_clean = yc_df.rename(columns={
        "name": "company_name",
        "all_locations": "location",
        "industry": "industry",
        "subindustry": "sector",
        "long_description": "description",
        "website": "company_website",
        "team_size": "num_employees",
        "status": "status"
    })

    yc_clean["investors"] = None
    yc_clean["funding_series"] = None
    yc_clean["funding_amount"] = None
    yc_clean["valuation"] = None
    yc_clean["source_url"] = None
    yc_clean["funding_date"] = None
    yc_clean["notes"] = None

    yc_clean = yc_clean[[
        "company_name",
        "investors",
        "funding_series",
        "funding_amount",
        "valuation",
        "location",
        "industry",
        "sector",
        "description",
        "source_url",
        "funding_date",
        "company_website",
        "num_employees",
        "status"
    ]]

    return yc_clean


