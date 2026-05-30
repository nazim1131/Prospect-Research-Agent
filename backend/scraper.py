import json
import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
# pyrefly: ignore [missing-import]
from groq import Groq
import time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ================================
# 🏆 Hackathon Template Notebook
# Prospect Research Agent
# ================================

# ========= CONFIG =========
# 🔑 Add your API key here
API_KEY = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=API_KEY)

# ========= REQUIRED FUNCTION =========
def enrich_company(url: str) -> dict:
    """
    Input: Company URL
    Output: Structured company profile
    """
    content = collect_content(url)
    
    emails = extract_emails(content)
    phones = extract_phones(content)
    
    try:
        ai_output = llm_extract(content)
        ai_output = ai_output.replace("```json", "")
        ai_output = ai_output.replace("```", "")
        ai_output = ai_output.strip()
        
        data = json.loads(ai_output)
    except Exception as e:
        print("JSON ERROR:", e)
        try:
            print("RAW OUTPUT:", ai_output)
        except:
            pass
        data = {}

    result = {
        "website_name": data.get("website_name", ""),
        "company_name": data.get("company_name", ""),
        "address": data.get("address", ""),
        "mobile_number": phones[0] if phones else "",
        "mail": emails,
        "core_service": data.get("core_service", ""),
        "target_customer": data.get("target_customer", ""),
        "probable_pain_point": data.get("probable_pain_point", ""),
        "outreach_opener": data.get("outreach_opener", "")
    }

    return result

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/125 Safari/537.36"
    )
}

KEYWORDS = [
    "about", "contact", "service", "services",
    "solution", "solutions", "company", "team"
]

def fetch_page(url):
    try:
        response = requests.get(
            url, headers=HEADERS, timeout=15
        )
        if response.status_code == 200:
            return response.text
        return ""
    except:
        return ""

def get_relevant_links(base_url):
    html = fetch_page(base_url)
    if not html:
        return []
    
    soup = BeautifulSoup(html, "html.parser")
    links = []
    
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if any(
            k in href.lower() for k in KEYWORDS
        ):
            links.append(
                urljoin(base_url, href)
            )
            
    return list(set(links))

def fallback_links(url):
    url = url.rstrip("/")
    return [
        f"{url}/about",
        f"{url}/contact",
        f"{url}/services"
    ]

def clean_html(html):
    soup = BeautifulSoup(
        html, "html.parser"
    )
    for tag in soup(
        [
            "script", "style", "nav",
            "footer", "noscript"
        ]
    ):
        tag.decompose()
        
    text = soup.get_text(
        separator=" ", strip=True
    )
    return text[:15000]

def extract_emails(text):
    emails = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text
    )
    return list(set(emails))

def extract_phones(text):
    pattern = r'(?:\+\d{1,3}[\s\-]?)?(?:\(?\d{2,4}\)?[\s\-]?)?\d{3,4}[\s\-]?\d{3,4}'
    matches = re.findall(pattern, text)
    
    valid = []
    for m in matches:
        digits = re.sub(r'\D', '', m)
        if 8 <= len(digits) <= 15:
            valid.append(m)
            
    return list(set(valid))

def collect_content(url):
    all_text = ""
    
    homepage = fetch_page(url)
    all_text += clean_html(homepage)
    
    links = get_relevant_links(url)
    if not links:
        links = fallback_links(url)
        
    for link in links[:5]:
        html = fetch_page(link)
        if html:
            all_text += "\n\n"
            all_text += clean_html(html)
        time.sleep(0.5)
        
    return all_text

def llm_extract(content):
    prompt = f"""
    You are a company research assistant.
    Use ONLY information present in the text.
    Do NOT invent information.
    If a value is missing, return an empty string.
    If website_name is missing, infer it from title/header.
    But do not invent company details.
    Return ONLY valid JSON.
    Required keys:
    website_name
    company_name
    address
    core_service
    target_customer
    probable_pain_point
    outreach_opener
    TEXT:
    {content[:12000]}
    """
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": "Return JSON only."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    
    output = response.choices[0].message.content
    return output
