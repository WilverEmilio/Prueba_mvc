# models/customer.py
import uuid
from sqlalchemy import Column, String, Integer
from sqlalchemy.dialects.mysql import CHAR 
from ..db.database import Base

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    address = Column(String(255), nullable=True)