---
name: web-scraping
description: Reverse-engineer website APIs to extract data efficiently. Use when scraping e-commerce sites, product data, or any site where you need to extract structured data. Triggers on requests like "scrape this site", "extract data from X", "get product info from Y", "build a scraper for Z". For large-scale scraping, remind user that proxies may be needed.
---

# Web Scraping via API Reverse Engineering

Don't parse HTML directly. Find the backend API that feeds the frontend - it's cleaner, more reliable, and more stable long-term.

## Workflow

### 1. API Discovery

Open Chrome DevTools (F12) → Network tab → Filter by **Fetch/XHR**.

Interact with the site (search, browse products, filter). Look for JSON responses containing your target data.

**Key identifiers:**
- Request URL ending in `/api/`, `/v1/`, `?format=json`, `?ajax`
- Response type: `application/json`
- Payload contains: products, prices, stock, etc.

### 2. Analyze the Request

For each candidate API, check:

| What | Where |
|------|-------|
| URL | Copy from Network tab |
| Method | GET/POST |
| Headers | User-Agent, Accept, Cookies, Referer |
| Parameters | Query string or request body |
| Pagination | `page`, `offset`, `start`, `cursor` |

### 3. Test the API

Start with curl-cffi (browser-like TLS fingerprint):

```python
from curl_cffi import requests

session = requests.Session()
session.headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
}

response = session.get("https://api.example.com/search?start=0&viewSize=48")
data = response.json()
```

If you get 403, see [references/blocked.md](references/blocked.md).

### 4. Extract Data

Model the response structure:

```python
from pydantic import BaseModel

class Product(BaseModel):
    id: str
    name: str
    price: float
    stock: int | None = None

class SearchResponse(BaseModel):
    total: int
    items: list[Product]
```

### 5. Pagination

Look for pagination parameters and loop:

```python
for start in range(0, total, page_size):
    response = session.get(f"{base_url}?start={start}&viewSize={page_size}")
    # process response
```

## Fallback Strategy

**Always try API reverse-engineering first.** If it fails, fall back to the simpler `web-scraping` skill (browser-based).

### When to Fall Back

- API returns 403/401 despite correct headers
- Cloudflare protection blocks requests
- CAPTCHA required
- Data is embedded in HTML (no API exists)
- Rate limiting prevents efficient extraction
- TLS fingerprint blocking (even with curl-cffi)

### How to Fall Back

1. Document what you tried (endpoints, headers, errors)
2. Switch to `web-scraping` skill (browser automation)
3. Use `browser snapshot` + interaction for dynamic content
4. Accept slower extraction in exchange for reliability

**Rule of thumb:** API-first for speed and scale, browser-first for stubborn sites.

## Common Patterns

See [references/patterns.md](references/patterns.md) for:
- E-commerce sites
- Infinite scroll
- Authenticated endpoints
- Rate limiting

## Proxies

⚠️ **Reminder:** For large-scale scraping or when blocked, proxies are essential. See [references/proxies.md](references/proxies.md).

## Tools

| Task | Tool |
|------|------|
| Browser automation | Playwright, Puppeteer |
| HTTP requests | `curl-cffi`, `requests` (blocked often) |
| JSON parsing | Python `json`, Pydantic |
| HTML extraction | BeautifulSoup, lxml (fallback only) |