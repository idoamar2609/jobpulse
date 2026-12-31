import hashlib

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl

app = FastAPI(title="JobPulse")
store: dict[str, str] = {}
clicks: dict[str, int] = {}

class ShortenRequest(BaseModel):
    url: HttpUrl

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/shorten")
def shorten(req: ShortenRequest):
    code = hashlib.sha256(str(req.url).encode()).hexdigest()[:8]
    store[code] = str(req.url)
    clicks.setdefault(code, 0)
    return {"code": code, "short_url": f"/r/{code}"}

@app.get("/r/{code}")
def resolve(code: str):
    if code not in store:
        raise HTTPException(404, "not found")
    clicks[code] += 1
    return {"url": store[code], "clicks": clicks[code]}

@app.get("/stats/{code}")
def stats(code: str):
    if code not in store:
        raise HTTPException(404, "not found")
    return {"code": code, "url": store[code], "clicks": clicks[code]}
