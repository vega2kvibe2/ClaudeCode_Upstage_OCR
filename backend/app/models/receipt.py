from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Receipt(Base):
    __tablename__ = "receipts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    store_name = Column(String, nullable=False)
    date = Column(Date, nullable=False)
    total_amount = Column(Float, nullable=False)
    category = Column(String)
    image_path = Column(String)
    raw_json = Column(Text)
    created_at = Column(DateTime, server_default=func.now())

    items = relationship(
        "ReceiptItem",
        back_populates="receipt",
        cascade="all, delete-orphan",
    )
