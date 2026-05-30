from pydantic import BaseModel, HttpUrl, Field
from typing import List, Optional
import datetime

class EnrichRequest(BaseModel):
    website_name: str
    url: str

class CompanyResponse(BaseModel):
    id: Optional[int] = None
    website_name: str
    company_name: str
    address: str
    mobile_number: str
    mail: List[str]
    core_service: str
    target_customer: str
    probable_pain_point: str
    outreach_opener: str
    created_at: Optional[datetime.datetime] = None

    class Config:
        orm_mode = True
        from_attributes = True
