from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.database import Base


class Query(Base):
    __tablename__ = "query_logs"

    id = Column(Integer, primary_key=True, index=True)
    text_chunk = Column(String, nullable=False)
    query = Column(String, nullable=False)
    relevant_sentence = Column(String, nullable=True)
    verification = Column(String, nullable=False)
    score = Column(Float, default=0.0)
    time = Column(DateTime(timezone=True), server_default=func.now())