"""SQLAlchemy models for business entities."""

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy.sql import func
import enum

Base = declarative_base()


class ProviderEnum(str, enum.Enum):
    bluesky = "bluesky"
    google = "google"


class CheerEnum(str, enum.Enum):
    happy = "happy"
    wonder = "wonder"
    sad = "sad"
    agry = "agry"
    desperate = "desperate"
    tense = "tense"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    provider = Column(Enum(ProviderEnum), nullable=False)
    provider_id = Column(String(255), nullable=False, unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    profile = relationship("Profile", back_populates="user", uselist=False)
    messages = relationship("Message", back_populates="user")


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    date = Column(DateTime(timezone=True), server_default=func.now())
    name = Column(String(255), nullable=False)
    sourname = Column(String(255), nullable=True)
    username = Column(String(255), unique=True, nullable=False)
    provider = Column(Enum(ProviderEnum), nullable=False)
    cheer = Column(Enum(CheerEnum), nullable=True)
    avatar = Column(String(500), unique=True, nullable=True)

    user = relationship("User", back_populates="profile")


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    text = Column(String, nullable=False)
    date = Column(DateTime(timezone=True), server_default=func.now())
    when_seen = Column(DateTime(timezone=True), nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    reply_to = Column(Integer, ForeignKey("messages.id"), nullable=True)
    

    user = relationship("User", back_populates="messages")
    parent = relationship("Message", remote_side=[id], back_populates="replies")
    replies = relationship("Message", back_populates="parent")
