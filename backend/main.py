import json
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import uvicorn

import models
import schemas
from database import engine, get_db
from scraper import enrich_company

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Prospect Research Agent")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For production, restrict this to the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/enrich", response_model=schemas.CompanyResponse)
def enrich_endpoint(request: schemas.EnrichRequest, db: Session = Depends(get_db)):
    """
    Enrich company information from URL and save to database.
    """
    # 1. Call the scraping/AI pipeline
    enriched_data = enrich_company(request.url)
    
    # 2. Combine request data and enriched data
    company_data = {
        "website_name": request.website_name,
        "company_name": enriched_data.get("company_name", ""),
        "address": enriched_data.get("address", ""),
        "mobile_number": enriched_data.get("mobile_number", ""),
        "mail": json.dumps(enriched_data.get("mail", [])),
        "core_service": enriched_data.get("core_service", ""),
        "target_customer": enriched_data.get("target_customer", ""),
        "probable_pain_point": enriched_data.get("probable_pain_point", ""),
        "outreach_opener": enriched_data.get("outreach_opener", "")
    }
    
    # 3. Save to database
    db_company = models.Company(**company_data)
    db.add(db_company)
    db.commit()
    db.refresh(db_company)
    
    # 4. Prepare response
    response_data = db_company.__dict__.copy()
    response_data["mail"] = json.loads(response_data["mail"]) if response_data.get("mail") else []
    
    return response_data

@app.get("/results", response_model=list[schemas.CompanyResponse])
def get_results(db: Session = Depends(get_db)):
    """
    Fetch all enriched companies from the database.
    """
    companies = db.query(models.Company).all()
    
    # Parse the JSON string mail lists back to Python lists
    results = []
    for company in companies:
        comp_dict = company.__dict__.copy()
        comp_dict["mail"] = json.loads(comp_dict["mail"]) if comp_dict.get("mail") else []
        results.append(comp_dict)
        
    return results

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
