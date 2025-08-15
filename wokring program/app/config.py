from functools import lru_cache
from pydantic import BaseModel
import os

class Settings(BaseModel):
    provider: str = os.getenv("PROVIDER", "ATTOM")
    attom_api_key: str | None = os.getenv("ATTOM_API_KEY")

    alert_delay_basic_hours: int = int(os.getenv("ALERT_DELAY_BASIC_HOURS", "6"))
    alert_delay_pro_hours: int = int(os.getenv("ALERT_DELAY_PRO_HOURS", "0"))
    alert_delay_agency_hours: int = int(os.getenv("ALERT_DELAY_AGENCY_HOURS", "0"))

    email_from: str | None = os.getenv("EMAIL_FROM")
    smtp_host: str | None = os.getenv("SMTP_HOST")
    smtp_port: int = int(os.getenv("SMTP_PORT", "587"))
    smtp_username: str | None = os.getenv("SMTP_USERNAME")
    smtp_password: str | None = os.getenv("SMTP_PASSWORD")

@lru_cache
def get_settings() -> Settings:
    return Settings()
