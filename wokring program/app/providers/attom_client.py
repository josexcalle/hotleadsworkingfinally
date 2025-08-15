import httpx
from datetime import datetime, timedelta

BASE_URL = "https://api.gateway.attomdata.com"

async def fetch_listings(api_key: str, city: str, state: str, min_price: int, max_price: int, limit: int = 200):
    # Minimal ATTOM example using Property API - listings by city/state
    # Docs: https://developer.attomdata.com/
    headers = {"apikey": api_key}
    # Endpoint choice may vary by your ATTOM package; this is a generic search example.
    # Fallback: return empty list if response not 200.
    params = {
        "city": city,
        "state": state,
        "minPrice": min_price,
        "maxPrice": max_price,
        "pageSize": min(limit, 200)
    }
    url = f"{BASE_URL}/propertyapi/v1.0.0/property/address"
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            r = await client.get(url, headers=headers, params=params)
            if r.status_code != 200:
                return []
            data = r.json()
    except Exception:
        return []
    # Normalize to our structure (mock fields if missing)
    out = []
    rows = data.get("property", []) if isinstance(data, dict) else []
    for i, p in enumerate(rows):
        addr = p.get("address", {})
        price = p.get("sale", {}).get("amount", 0) or p.get("assessment", {}).get("appraised", 0) or 0
        out.append({
            "ext_id": str(p.get("identifier", {}).get("apn") or f"{addr.get('oneLine')}-{i}"),
            "city": addr.get("locality", city),
            "state": addr.get("countrySubd", state),
            "address": addr.get("oneLine", "Unknown"),
            "postal_code": addr.get("postal1", ""),
            "property_type": p.get("summary", {}).get("propclass", "residential"),
            "price": int(price) if isinstance(price, (int,float)) else 0,
            "photos": p.get("building", {}).get("rooms", 0) or 0,
            "days_on_market": 30,
            "list_date": datetime.utcnow().isoformat(),
            "agent": p.get("owner1", {}).get("fullName", ""),
            "brokerage": "",
            "phone": "",
            "email": "",
            "url": "",
        })
    return out
