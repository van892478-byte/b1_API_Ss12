from fastapi import FastAPI, status, Depends, HTTPException
from starlette import status
from database import Base, engine, handle_connect_db
from schemas import CreateUserRequest, AccountResponse
from sqlalchemy.orm import Session
import models
import account_service
Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/")
def home():
    return {"Hello": "World"}

@app.post("/account_user", status_code=status.HTTP_201_CREATED, response_model=AccountResponse)
def account_user(new_account: CreateUserRequest, db: Session = Depends(handle_connect_db)):
    new_account_db = account_service.handle_create_account_service(db=db, new_account=new_account)
    return {"message": "Thêm dữ liệu thành công",
            "data": new_account_db}
