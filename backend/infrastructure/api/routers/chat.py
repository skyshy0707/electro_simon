"""Chat router with Bearer-authenticated HTTP endpoints."""

from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from infrastructure.services.handlers import handle_get_messages, handle_create_message
from infrastructure.services.utils import extract_user

router = APIRouter(prefix="/chat", tags=["chat"])

security = HTTPBearer()


def get_db():
    from infrastructure.db.database import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


async def get_current_user(
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> int:
    """Validate Bearer token and return user ID (HTTP variant via Depends)."""
    token = credentials.credentials
    headers = dict(request.headers)
    headers["Authorization"] = f"Bearer {token}"
    return await extract_user(headers)


@router.get("")
async def get_chat(
    last_id: Optional[int] = Query(None, ge=0),
    keyword: Optional[str] = Query(None),
    since_date: Optional[str] = Query(None),
    to_date: Optional[str] = Query(None),
    limit: Optional[int] = Query(None, ge=1, le=1000),
    db=Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    """Get chat messages for the authenticated user with pagination and filters."""
    return await handle_get_messages(
        db=db,
        user_id=user_id,
        last_id=last_id,
        keyword=keyword,
        since_date=since_date,
        to_date=to_date,
    )


@router.post("/w-message")
async def create_message(
    text: str,
    reply_to: Optional[int] = None,
    db=Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    """Create a new message (response) in the chat."""
    return await handle_create_message(
        db=db,
        user_id=user_id,
        text=text,
        reply_to=reply_to,
    )