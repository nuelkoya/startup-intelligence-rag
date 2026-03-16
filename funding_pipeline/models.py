from pydantic import BaseModel
from typing import List, Optional

class FundingEvent(BaseModel):
    company_name: str
    investors: List[str]
    funding_series: Optional[str]
    funding_amount: Optional[str]
    valuation: Optional[str]
    source_url: str
