
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from internal.schemas.auth_schema import RegisterRequest, LoginRequest
from internal.database.connection import get_db
from internal.repository.user_repository import UserRepository
from internal.service.auth_service import AuthService

router = APIRouter()

@router.post("/register")
def register(req: RegisterRequest, db: Session = Depends(get_db)):

    repo = UserRepository(db)
    service = AuthService(repo)

    token = service.register(req.email, req.password)

    return {"token": token}


@router.post("/login")
def login(req: LoginRequest, db: Session = Depends(get_db)):

    repo = UserRepository(db)
    service = AuthService(repo)

    token = service.login(req.email, req.password)

    return {"token": token}
