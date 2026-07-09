
from pydantic import BaseModel,Field, EmailStr, ConfigDict

#lop pydantic schema : de validate du lieu nguoi dung gui

class CreateUserRequest(BaseModel):
    __tablename__ = "create_user"
    username: str = Field(...)
    email: EmailStr = Field(...)
    password: str = Field(...)

class AccountResponse(BaseModel):
    id: int
    username: str
    email: str
    is_status: bool
    created_at: str

    model_config = ConfigDict(from_attributes=True)

class CreateAccountResponse(BaseModel):
    message: str
    data : AccountResponse