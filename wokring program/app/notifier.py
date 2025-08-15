from .config import get_settings
import aiosmtplib
from email.message import EmailMessage

def render_email_html(payload: dict) -> str:
    return f"""<html><body>
    <h3>Hot Lead: {payload.get('address','')}</h3>
    <ul>
      <li>Price: {payload.get('price')}</li>
      <li>Photos: {payload.get('photos')}</li>
      <li>Days on market: {payload.get('days_on_market')}</li>
      <li>Agent: {payload.get('agent','')}</li>
      <li>Brokerage: {payload.get('brokerage','')}</li>
      <li>Phone: {payload.get('phone','')}</li>
      <li>Email: {payload.get('email','')}</li>
      <li>URL: <a href="{payload.get('url','')}">Listing</a></li>
    </ul>
    </body></html>"""

async def send_email(to_email: str, subject: str, html: str):
    s = get_settings()
    if not (s.smtp_host and s.smtp_username and s.smtp_password and s.email_from):
        return False
    msg = EmailMessage()
    msg["From"] = s.email_from
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content("HTML email required")
    msg.add_alternative(html, subtype="html")
    await aiosmtplib.send(
        msg,
        hostname=s.smtp_host,
        port=s.smtp_port,
        username=s.smtp_username,
        password=s.smtp_password,
        start_tls=True,
    )
    return True
