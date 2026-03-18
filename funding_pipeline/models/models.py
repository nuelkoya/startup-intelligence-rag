from pydantic import BaseModel
from typing import List, Optional, Union

class FundingEvent(BaseModel):
    company_name: str
    investors: List[str]
    funding_series: Optional[Union[str, int]]
    funding_amount: Optional[Union[str, int]]
    valuation: Optional[Union[str, int]]
    location: Optional[str] = None
    industry: Optional[str] = None
    sector: Optional[str] = None
    description: Optional[str] = None
    source_url: Optional[str] = None
    funding_date: Optional[str] = None  
    company_website: Optional[str] = None
    num_employees: Optional[Union[int, str]] = None
    status: Optional[str] = None  

