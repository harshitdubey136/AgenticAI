from datetime import timedelta
from typing import Optional

from fastapi import Depends, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import JWTError

from app.config import settings
from app.database import get_db
from app.models.user import User as DBUser
from app.schemas.user import UserCreate, UserInDB, User, TokenData
from app.utils.security import verify_password, get_password_hash, create_access_token, decode_access_token
from app.exceptions import CREDENTIALS_EXCEPTION, INCORRECT_CREDENTIALS_EXCEPTION, USER_NOT_FOUND_EXCEPTION, USER_ALREADY_EXISTS_EXCEPTION

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

def get_user_by_username(db: Session, username: str) -> Optional[DBUser]:
    return db.query(DBUser).filter(DBUser.username == username).first()

def authenticate_user(db: Session, username: str, password: str) -> Optional[DBUser]:
    user = get_user_by_username(db, username)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user

def create_user(db: Session, user: UserCreate) -> DBUser:
    db_user = get_user_by_username(db, user.username)
    if db_user:
        raise USER_ALREADY_EXISTS_EXCEPTION
    
    hashed_password = get_password_hash(user.password)
    db_user = DBUser(username=user.username, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    payload = decode_access_token(token)
    username: str = payload.get("sub")
    if username is None:
        raise CREDENTIALS_EXCEPTION
    token_data = TokenData(username=username)
    user = get_user_by_username(db, username=token_data.username)
    if user is None:
        raise CREDENTIALS_EXCEPTION
    return User.model_validate(user)

async def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    # Add any active checks here if needed
    return current_user