
import pandas as pd

def build_companies_funding(yc_df, tc_df):
    #Companies
    yc_companies = yc_df[["company_name", "location", "industry", "sector", "description"]].copy()
    tc_companies = tc_df[["company_name", "location", "industry", "sector", "description"]].copy()

    yc_companies["source"] = "yc"
    tc_companies["source"] = "tc"

    all_companies = pd.concat([yc_companies, tc_companies], ignore_index=True)
    all_companies = all_companies.drop_duplicates(subset="company_name", keep="first").reset_index(drop=True)
    all_companies["company_id"] = all_companies.index + 1  # unique ID

    #Fundings
    yc_fundings = yc_df[["company_name", "funding_series", "funding_amount", "valuation", "investors"]].copy()
    tc_fundings = tc_df[["company_name", "funding_series", "funding_amount", "valuation", "investors"]].copy()

    yc_fundings["source"] = "yc"
    tc_fundings["source"] = "tc"
    all_fundings = pd.concat([yc_fundings, tc_fundings], ignore_index=True)

    # Map company_id
    all_fundings = all_fundings.merge(all_companies[["company_name", "company_id"]], on="company_name", how="left")

    return all_companies, all_fundings