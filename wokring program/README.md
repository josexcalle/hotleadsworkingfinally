# HotLeads — Render-Ready Backend (Python 3.11)

This build avoids heavy wheels (no pandas/numpy), pins Python to **3.11.9** via `runtime.txt`, and exports CSV using the stdlib.

## Deploy on Render

1. **Create a new Web Service** from this repo (or upload the zip below).
2. **Environment → Root Directory**: *(leave blank)*
3. **Build Command**:
   ```
   pip install --upgrade pip setuptools wheel && pip install -r requirements.txt
   ```
4. **Start Command**:
   ```
   uvicorn api:app --host 0.0.0.0 --port $PORT
   ```
5. **Environment Variables** (at minimum):
   - `PROVIDER=ATTOM`
   - `ATTOM_API_KEY=your_key`
   - Optional email: `EMAIL_FROM, SMTP_HOST, SMTP_PORT=587, SMTP_USERNAME, SMTP_PASSWORD`
   - Optional delays: `ALERT_DELAY_BASIC_HOURS=6`, `ALERT_DELAY_PRO_HOURS=0`, `ALERT_DELAY_AGENCY_HOURS=0`

## Endpoints

- `POST /api/users`
- `GET /api/leads?city=Miami&state=FL&hot_only=true`
- `GET /api/leads/export?city=Miami&state=FL&format=csv`
- `POST /api/alerts/dispatch` (call from a cron)

## Notes
- ATTOM endpoint may vary by your package; `app/providers/attom_client.py` shows a simple pattern and safe fallbacks.
- CSV export does **not** require pandas.
