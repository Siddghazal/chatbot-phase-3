from sqlmodel import Session, select
from fastapi import HTTPException
from typing import Optional
from ..models.user import User
from ..database.database import get_session
from .auth_service import auth_services


class UserService:
    @staticmethod
    def create_user(session: Session, email: str, password: str) -> User:
        """Create a new user with hashed password"""
        # Check if user already exists
        existing_user = session.exec(select(User).where(User.email == email)).first()

        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")

        # Hash the password
        hashed_password = auth_services.get_password_hash(password)

        # Create new user
        user = User(
            email=email,
            password_hash=hashed_password
        )

        session.add(user)
        session.commit()
        session.refresh(user)

        return user

    @staticmethod
    def get_user_by_email(session: Session, email: str) -> Optional[User]:
        """Get a user by email"""
        statement = select(User).where(User.email == email)
        user = session.exec(statement).first()
        return user

    @staticmethod
    def get_user_by_id(session: Session, user_id: str) -> Optional[User]:
        """Get a user by ID"""
        statement = select(User).where(User.id == user_id)
        user = session.exec(statement).first()
        return user