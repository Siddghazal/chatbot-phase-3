from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from datetime import timedelta
from typing import Dict, Any
from ..database.database import get_session
from ..models.user import User
from ..services.auth_service import auth_services, Token
from ..services.user_service import UserService
from pydantic import BaseModel


router = APIRouter(prefix="/auth", tags=["Authentication"])


class UserCreate(BaseModel):
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str


class UserResponse(BaseModel):
    id: str
    email: str
    created_at: str

    class Config:
        from_attributes = True


class AuthResponse(BaseModel):
    user: UserResponse
    access_token: str
    token_type: str = "bearer"


@router.post("/signup", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def signup(user_data: UserCreate, session: Session = Depends(get_session)):
    """Register a new user account"""
    try:
        # Create the user
        user = UserService.create_user(
            session=session,
            email=user_data.email,
            password=user_data.password
        )

        # Create access token
        access_token_expires = timedelta(minutes=auth_services.access_token_expire_minutes)
        access_token = auth_services.create_access_token(
            data={"sub": user.email}, expires_delta=access_token_expires
        )

        # Return the user data
        return AuthResponse(
            user=UserResponse(
                id=user.id,
                email=user.email,
                created_at=str(user.created_at)
            ),
            access_token=access_token
        )
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during user registration"
        )


@router.post("/signin", response_model=AuthResponse)
def signin(user_credentials: UserLogin, session: Session = Depends(get_session)):
    """Sign in to existing account"""
    user = auth_services.authenticate_user(
        session=session,
        email=user_credentials.email,
        password=user_credentials.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token_expires = timedelta(minutes=auth_services.access_token_expire_minutes)
    access_token = auth_services.create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )

    return AuthResponse(
        user=UserResponse(
            id=user.id,
            email=user.email,
            created_at=str(user.created_at)
        ),
        access_token=access_token
    )


@router.post("/signout")
def signout():
    """Sign out of current session"""
    # In a real implementation, you might want to invalidate the token
    # For now, we just return a success response
    return {"success": True}