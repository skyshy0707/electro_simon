"""Pydantic схемы для валидации данных бизнес-слоя (domain/app).

Содержит схемы для:
- Message (создание, ответ, список)
- Профиль (ответ)
- Чат (ответы конечных точек)
- OAuth (ответы bluesky_oauth, google_oauth)
"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


# --- Перечисления ---

class ProviderEnum(str, Enum):
    bluesky = "bluesky"
    google = "google"


class CheerEnum(str, Enum):
    happy = "happy"
    wonder = "wonder"
    sad = "sad"
    agry = "agry"
    desperate = "desperate"
    tense = "tense"


# --- Сообщения (Message) ---

class MessageBase(BaseModel):
    text: str = Field(..., description="Текст сообщения")
    reply_to: Optional[int] = Field(None, description="ID сообщения, на которое отвечает")


class MessageCreate(MessageBase):
    """Схема для создания сообщения (POST /w-message)."""
    pass


class MessageResponse(MessageBase):
    """Схема ответа сообщения (id, text, date, user_id, reply_to)."""
    id: int
    date: datetime
    user_id: int

    class Config:
        from_attributes = True


class MessagesList(BaseModel):
    """Схема ответа списка сообщений (GET /chat)."""
    messages: List[MessageResponse]
    total: int = 0


# --- Профиль (Profile) ---

class ProfileBase(BaseModel):
    name: str
    sourname: Optional[str] = None
    username: str
    provider: ProviderEnum
    cheer: Optional[CheerEnum] = None


class ProfileResponse(ProfileBase):
    """Схема ответа профиля."""
    id: int
    user_id: int
    date: datetime

    class Config:
        from_attributes = True


# --- Чат (Chat endpoints) ---

class ChatMessageResponse(MessageResponse):
    """Ответ при создании сообщения (POST /w-message)."""
    pass


class ChatMessagesResponse(MessagesList):
    """Ответ при получении списка сообщений (GET /chat)."""
    pass


# --- OAuth (bluesky_oauth, google_oauth endpoints) ---

class OAuthUrlResponse(BaseModel):
    """Ответ на запрос OAuth URL (GET /oauth-url)."""
    oauth_url: str


class AccessTokenResponse(BaseModel):
    """Ответ на обмен кода на токен (POST /access-token)."""
    access_token: str


class OAuthDataResponse(BaseModel):
    """Ответ на запрос данных провайдера (GET /oauth-data, только Bluesky)."""
    provider: str
    client_id: Optional[str] = None
    redirect_uri: Optional[str] = None
    scopes: Optional[List[str]] = None
