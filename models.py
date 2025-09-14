from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from database import base


class Tasks(base):

    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, index=True)
    completed = Column(Boolean, index=True, default=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
