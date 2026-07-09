from models import AccountUserModal
from schemas import CreateUserRequest
from sqlalchemy.orm import Session

def handle_create_account_service(new_account: CreateUserRequest, db: Session):
    new_account_db = AccountUserModal(
        username=new_account.username,
        email=new_account.email,
        password=new_account.password
    )
    db.add(new_account_db)
    db.commit()
    db.refresh(new_account_db)
    return new_account_db