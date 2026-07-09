from database import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func

class AccountUserModal(Base):
    __tablename__ = "account_user"

    #thêm các cột
    id = Column(Integer, autoincrement=True, primary_key=True,index=True)
    username = Column(String(25), nullable=False, unique=True)
    password = Column(String(99) , nullable=False)
    email = Column(String(25), nullable=False, unique=True)
    is_status = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=func.now())
    