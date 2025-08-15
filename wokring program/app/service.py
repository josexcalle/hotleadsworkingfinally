from datetime import datetime, timedelta
from .store import Store
from .config import get_settings
from .models import Listing
from .notifier import render_email_html, send_email
from .providers.attom_client import fetch_listings
import asyncio

def score(row: dict) -> int:
    # Simple hotness score
    s = 0
    if row.get("days_on_market", 0) >= 30: s += 3
    if row.get("photos", 99) <= 8: s += 3
    if row.get("price", 0) >= 250000: s += 1
    return s

async def get_leads(city: str, state: str, hot_only: bool, limit: int, min_dom: int, max_photos: int, min_price: int, max_price: int, allowed_types: list[str]):
    s = get_settings()
    store = Store()
    rows = []
    if s.provider == "ATTOM" and s.attom_api_key:
        rows = await fetch_listings(s.attom_api_key, city, state, min_price, max_price, limit)
    # Score + filter
    out = []
    for r in rows:
        r["high_dom"] = r.get("days_on_market", 0) >= min_dom
        r["low_photos"] = r.get("photos", 99) <= max_photos
        r["is_new"] = True
        r["score"] = score(r)
        if hot_only and not (r["high_dom"] and r["low_photos"]): 
            continue
        rec = store.upsert_listing(r)
        out.append(r)
    # sort by score desc
    out.sort(key=lambda x: (-x.get("score", 0), -x.get("days_on_market", 0)))
    return out[:limit]

async def dispatch_due_alerts():
    s = get_settings()
    store = Store()
    now = datetime.utcnow()
    due = store.due_notifications(now)
    for n in due:
        listing = store.db.get(Listing, n.listing_id)
        user = store.db.get(type(Store()).db.get.__self__.__class__.__mro__[1], n.user_id)  # not used; keeping compatibility
        if not listing:
            store.mark_sent(n.id); continue
        payload = {
            "address": listing.address,
            "price": listing.price,
            "photos": listing.photos,
            "days_on_market": listing.days_on_market,
            "agent": listing.agent,
            "brokerage": listing.brokerage,
            "phone": listing.phone,
            "email": listing.email,
            "url": listing.url,
        }
        html = render_email_html(payload)
        # You can extend to webhook. For now, email only if configured.
        await send_email(user.email if user else s.email_from or "", f"Hot Lead: {listing.address}", html)
        store.mark_sent(n.id)
