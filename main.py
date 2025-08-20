from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from datetime import datetime, timedelta
import string
import random
app = FastAPI()
db = {}
class ShortenRequest(BaseModel):
    url: HttpUrl
    validity: int = 30 
    shortcode: str = None
def generate_shortcode(length=5):
    """Generate a random shortcode if not provided."""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
@app.post("/shorturls", status_code=201)
async def create_short_url(req: ShortenRequest):
    code = req.shortcode or generate_shortcode()
    if code in db:
        raise HTTPException(status_code=409, detail="Shortcode already exists")
    expiry = datetime.utcnow() + timedelta(minutes=req.validity)
    db[code] = {
        "url": req.url,
        "expiry": expiry
    }
    return {
        "shortLink": f"http://localhost:8000/{code}",
        "expiry": expiry.strftime("%Y-%m-%dT%H:%M:%SZ")
    }