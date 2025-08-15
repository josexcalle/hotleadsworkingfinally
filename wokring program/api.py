from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from app.service import get_leads, dispatch_due_alerts
from app.store import Store
from app.config import get_settings

app = FastAPI(title="Hot Leads API — Render Ready")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class UserIn(BaseModel):
    email: EmailStr
    tier: str  # BASIC | PRO | AGENCY
    city: str
    state: str
    phone: str | None = ""
    webhook_url: str | None = ""
    delay_minutes: int | None = 0

@app.post("/api/users")
async def create_or_update_user(u: UserIn):
    s = Store()
    user = s.upsert_user(u.email, u.tier.upper(), u.city, u.state.upper(), u.phone or "", u.webhook_url or "", u.delay_minutes or 0)
    return {"ok": True, "id": user.id}

@app.get("/api/leads")
async def api_leads(city: str = Query(...), state: str = Query(...), hot_only: bool = Query(True), min_dom: int = Query(30), max_photos: int = Query(8), min_price: int = Query(200000), max_price: int = Query(5000000), allowed_types: str = Query("residential,condo,townhouse,single_family"), limit: int = Query(200)):
    types = [t.strip() for t in allowed_types.split(",") if t.strip()]
    return await get_leads(city=city, state=state, hot_only=hot_only, limit=limit, min_dom=min_dom, max_photos=max_photos, min_price=min_price, max_price=max_price, allowed_types=types)

@app.post("/api/alerts/dispatch")
async def api_dispatch():
    await dispatch_due_alerts()
    return {"ok": True}

# CSV export without pandas
from fastapi.responses import PlainTextResponse

@app.get("/api/leads/export", response_class=PlainTextResponse)
async def api_export(city: str, state: str, hot_only: bool = True, min_dom: int = 30, max_photos: int = 8, min_price: int = 200000, max_price: int = 5000000, allowed_types: str = "residential,condo,townhouse,single_family"):
    rows = await get_leads(city=city, state=state, hot_only=hot_only, limit=1000, min_dom=min_dom, max_photos=max_photos, min_price=min_price, max_price=max_price, allowed_types=[t.strip() for t in allowed_types.split(',') if t.strip()])
    cols = ["address","price","photos","days_on_market","agent","brokerage","phone","email","url","score"]
    out = ",".join(cols)+"\n"
    for r in rows:
        vals = [str(r.get(c,"")) for c in cols]
        safe = [v.replace('"','""') for v in vals]
        out += ",".join([f'"{v}"' for v in safe]) + "\n"
    return out
