"""Shared chat business logic handlers (used by both HTTP and WebSocket)."""

from datetime import datetime
from typing import Optional

from infrastructure.db.dao import MessageDAO


async def handle_get_messages(
    db,
    user_id: int,
    offset: int = 0,
    keyword: Optional[str] = None,
    since_date: Optional[datetime] = None,
    to_date: Optional[datetime] = None,
    limit: Optional[int] = None,
) -> list:
    """Get messages for a user with pagination and filters."""
    dao = MessageDAO(db)

    parsed_since = datetime.fromisoformat(since_date) if since_date else None
    parsed_to = datetime.fromisoformat(to_date) if to_date else None

    messages = dao.get_messages(
        user_id=user_id,
        offset=offset,
        keyword=keyword,
        since_date=parsed_since,
        to_date=parsed_to,
    )

    return [
        {
            "id": m.id,
            "text": m.text,
            "date": m.date.isoformat() if m.date else None,
            "user_id": m.user_id,
            "reply_to": m.reply_to,
        }
        for m in messages
    ]


async def handle_create_message(
    db,
    user_id: int,
    text: str,
    reply_to: Optional[int] = None,
) -> dict:
    """Create a new message (response) in the chat."""
    from infrastructure.db.models import Message

    message = Message(
        text=text,
        user_id=user_id,
        reply_to=reply_to,
    )
    db.add(message)
    db.commit()
    db.refresh(message)

    return {
        "id": message.id,
        "text": message.text,
        "date": message.date.isoformat() if message.date else None,
        "user_id": message.user_id,
        "reply_to": message.reply_to,
    }


async def sync_profile_from_oauth(
    db,
    user_id: int,
    username: str,
    provider: str,
) -> dict:
    """Синхронизация профиля пользователя после OAuth.

    По требованию CLAUDE.md п.II.1.3:
    - Поиск профиля по provider + user_id
    - PUT синхронизация только по username
    - PUT используется, так как PATCH не создает объект, что противоречит соглашениям

    Returns updated profile dict.
    """
    from infrastructure.db.models import Profile

    profile = db.query(Profile).filter(Profile.user_id == user_id).first()

    if profile:
        # Профиль существует — обновляем только username (PUT синтаксис)
        profile.username = username
        db.commit()
        db.refresh(profile)
        return {
            "id": profile.id,
            "user_id": profile.user_id,
            "date": profile.date.isoformat() if profile.date else None,
            "name": profile.name,
            "sourname": profile.sourname,
            "username": profile.username,
            "provider": profile.provider,
            "cheer": profile.cheer,
        }
    else:
        # Профиля нет — создаём новый с синхронизацией username
        # Используем PUT-синтаксис: создаём объект с username
        from infrastructure.db.models import Profile as ProfileModel

        new_profile = ProfileModel(
            user_id=user_id,
            name="",
            sourname=None,
            username=username,
            provider=provider,
        )
        db.add(new_profile)
        db.commit()
        db.refresh(new_profile)
        return {
            "id": new_profile.id,
            "user_id": new_profile.user_id,
            "date": new_profile.date.isoformat() if new_profile.date else None,
            "name": new_profile.name,
            "sourname": new_profile.sourname,
            "username": new_profile.username,
            "provider": new_profile.provider,
            "cheer": new_profile.cheer,
        }