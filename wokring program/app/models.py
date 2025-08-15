from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer, DateTime
from datetime import datetime

class Base(DeclarativeBase):
    pass

class Listing(Base):
    __tablename__ = "listings"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    ext_id: Mapped[str] = mapped_column(String, index=True)
    city: Mapped[str] = mapped_column(String, index=True)
    state: Mapped[str] = mapped_column(String, index=True)
    address: Mapped[str] = mapped_column(String)
    postal_code: Mapped[str] = mapped_column(String)
    property_type: Mapped[str] = mapped_column(String)
    price: Mapped[int] = mapped_column(Integer)
    photos: Mapped[int] = mapped_column(Integer)
    days_on_market: Mapped[int] = mapped_column(Integer)
    list_date: Mapped[datetime] = mapped_column(DateTime)
    agent: Mapped[str] = mapped_column(String)
    brokerage: Mapped[str] = mapped_column(String)
    phone: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String)
    url: Mapped[str] = mapped_column(String)
    first_seen: Mapped[datetime] = mapped_column(DateTime)
    last_seen: Mapped[datetime] = mapped_column(DateTime)
    last_price: Mapped[int] = mapped_column(Integer, default=0)
    last_photos: Mapped[int] = mapped_column(Integer, default=0)

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    tier: Mapped[str] = mapped_column(String)  # BASIC | PRO | AGENCY
    city: Mapped[str] = mapped_column(String)
    state: Mapped[str] = mapped_column(String)
    phone: Mapped[str] = mapped_column(String)  # optional
    webhook_url: Mapped[str] = mapped_column(String)  # optional per-user webhook
    delay_minutes: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class LeadNotification(Base):
    __tablename__ = "lead_notifications"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, index=True)
    listing_id: Mapped[int] = mapped_column(Integer, index=True)
    due_at: Mapped[datetime] = mapped_column(DateTime, index=True)
    sent_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    channel: Mapped[str] = mapped_column(String)  # email | webhook
