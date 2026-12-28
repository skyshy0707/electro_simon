"""Data Access Layer for chat application."""

from datetime import datetime
from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import desc

from infrastructure.db.models import User, Profile, Message, ProviderEnum, CheerEnum


class MessageDAO:
    """DAO for Message entity."""

    def __init__(self, session: Session):
        self.session = session

    def create_message(
        self,
        text: str,
        user_id: int,
        reply_to: Optional[int] = None,
    ) -> Message:
        """Create a new message."""
        message = Message(
            text=text,
            user_id=user_id,
            reply_to=reply_to,
        )
        self.session.add(message)
        self.session.commit()
        self.session.refresh(message)
        return message

    def get_messages(
        self,
        user_id: int,
        last_id: Optional[int] = None,
        keyword: Optional[str] = None,
        since_date: Optional[datetime] = None,
        to_date: Optional[datetime] = None,
    ) -> List[Message]:
        """Get messages for a user with pagination by ID.

        Uses last_id to fetch messages older than this ID.
        If last_id is None, returns the most recent messages.

        For backward scrolling (older messages), use last_id as the highest ID to exclude.
        For forward scrolling (newer messages), use last_id as the lowest ID to include/exclude.
        """
        query = self.session.query(Message).filter(Message.user_id == user_id)

        if last_id is not None:
            # Get messages with ID less than last_id (older messages)
            query = query.filter(Message.id < last_id)

        if keyword:
            query = query.filter(Message.text.ilike(f"%{keyword}%"))

        if since_date:
            query = query.filter(Message.date >= since_date)

        if to_date:
            query = query.filter(Message.date <= to_date)

        query = query.order_by(desc(Message.id))

        if last_id is None:
            query = query.limit(10)

        return query.all()


class ProfileDAO:
    """DAO for Profile entity."""

    def __init__(self, session: Session):
        self.session = session

    def create_profile(
        self,
        user_id: int,
        name: str,
        username: str,
        provider: ProviderEnum,
        sourname: Optional[str] = None,
        cheer: Optional[CheerEnum] = None,
    ) -> Profile:
        """Create a new profile."""
        profile = Profile(
            user_id=user_id,
            name=name,
            sourname=sourname,
            username=username,
            provider=provider,
            cheer=cheer,
        )
        self.session.add(profile)
        self.session.commit()
        self.session.refresh(profile)
        return profile

    def get_profile_by_user_id(self, user_id: int) -> Optional[Profile]:
        """Get profile by user ID."""
        return self.session.query(Profile).filter(Profile.user_id == user_id).first()

    def get_profile_by_username(self, username: str) -> Optional[Profile]:
        """Get profile by username."""
        return self.session.query(Profile).filter(Profile.username == username).first()

    def update_cheer(self, user_id: int, cheer: Optional[CheerEnum]) -> Optional[Profile]:
        """Update user's cheer mood."""
        profile = self.get_profile_by_user_id(user_id)
        if profile:
            profile.cheer = cheer
            self.session.commit()
            self.session.refresh(profile)
        return profile


class UserDAO:
    """DAO for User entity."""

    def __init__(self, session: Session):
        self.session = session

    def create_user(
        self,
        provider: ProviderEnum,
        provider_id: str,
    ) -> User:
        """Create a new OAuth user."""
        user = User(
            provider=provider,
            provider_id=provider_id,
        )
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    def get_user_by_provider_id(
        self,
        provider: ProviderEnum,
        provider_id: str,
    ) -> Optional[User]:
        """Get user by provider and provider ID."""
        return (
            self.session.query(User)
            .filter(User.provider == provider, User.provider_id == provider_id)
            .first()
        )

    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """Get user by ID."""
        return self.session.query(User).filter(User.id == user_id).first()
