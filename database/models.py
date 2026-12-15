from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from database.connection import Base

class DatasetRecord(Base):
    __tablename__ = "datasets"
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    filename: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[object] = mapped_column(DateTime, server_default=func.now())
