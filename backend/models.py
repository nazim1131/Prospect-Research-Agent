from sqlalchemy import Column, Integer, String, Text, DateTime
import datetime
from database import Base

class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    website_name = Column(String, index=True)
    company_name = Column(String)
    address = Column(String)
    mobile_number = Column(String)
    mail = Column(String) # Store as JSON string since SQLite doesn't have native Array
    core_service = Column(Text)
    target_customer = Column(Text)
    probable_pain_point = Column(Text)
    outreach_opener = Column(Text)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
