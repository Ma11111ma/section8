from fastapi import Depends, HTTPException, status
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from typing import Optional

import crud
import schemas
from config import settings
from database import get_session
from auth_deps import oauth2_scheme


async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_session)) -> schemas.User:
    print(f"--- [get_current_user] 1. Token received: {token[:30]}...")
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.JWT_ALGORITHM]
        )
        print(f"--- [get_current_user] 2. Payload decoded: {payload}")

        email: Optional[str] = payload.get("sub")
        if email is None:
            print("--- [get_current_user] ❌ ERROR: 'sub' not in payload")
            raise credentials_exception
            print(f"--- [get_current_user] 3. Email from token: {email}")
    except JWTError as e:
        print(f"--- [get_current_user] ❌ ERROR: JWTError - {e}") 
        raise credentials_exception
    
    user = crud.get_user_by_email(db, email=email)
    if user is None:
        print(f"--- [get_current_user] ❌ ERROR: User '{email}' not found in DB") 
        raise credentials_exception
    
    print(f"--- [get_current_user] 4. User found in DB: {user.email}") 
    return user