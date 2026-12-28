"""Общие утилиты для всего backend."""

from typing import Optional, Dict

from fastapi import HTTPException

from domain.auth.oauth.providers.bluesky.service import bluesky_oauth
from domain.auth.oauth.providers.google.service import google_oauth


async def extract_user(headers: Dict[str, str]) -> int:
    """Извлекает user_id из Authorization заголовка через OAuth-провайдер.

    Используется и HTTP, и WebSocket для единой логики аутентификации.

    Для OAuth 2.0 Google: Bearer-token only
    Для OAuth 2.1 Bluesky: Bearer-token + X-User-DID header
    """
    if not headers:
        raise HTTPException(status_code=401, detail="Missing headers")

    authorization = headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Missing or invalid Authorization header. Expected: Bearer <access-token>",
        )

    token = authorization[7:]
    provider = headers.get("X-Auth-Provider", "google").lower()

    # Select the OAuth service for the given provider
    oauth_service = {
        "google": google_oauth,
        "bluesky": bluesky_oauth,
    }.get(provider)

    if oauth_service is None:
        raise HTTPException(
            status_code=401,
            detail=f"Invalid OAuth provider: {provider}",
        )

    # For Bluesky OAuth 2.1 also require X-User-DID header
    if provider == "bluesky":
        user_did = headers.get("X-User-DID")
        if not user_did:
            raise HTTPException(
                status_code=401,
                detail="Bluesky authentication requires X-User-DID header",
            )

    # Verify the access token with the OAuth provider
    try:
        verified = await oauth_service.verify_token(token=token)
    except AttributeError:
        raise HTTPException(
            status_code=501,
            detail=f"Token verification not implemented for {provider}",
        )
    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=f"Token verification failed: {str(e)}",
        )

    if not verified:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired access token",
        )

    # TODO: Extract real user_id from verified token payload (sub/uid etc.)
    return 1
