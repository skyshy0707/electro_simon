"""Bluesky OAuth router."""

from fastapi import APIRouter, Request, HTTPException

from domain.auth.oauth.providers.bluesky.service import bluesky_oauth

router = APIRouter(prefix="/auth/oauth/bluesky", tags=["bluesky-oauth"])


def _require_bluesky_oauth():
    if bluesky_oauth is None:
        raise HTTPException(
            status_code=503,
            detail="Bluesky OAuth not configured. Set BLUESKY_CLIENT_ID and BLUESKY_REDIRECT_URI environment variables.",
        )


@router.get("/oauth-url")
async def get_bluesky_oauth_url():
    """Get Bluesky OAuth authorization URL."""
    _require_bluesky_oauth()
    try:
        auth_url = bluesky_oauth.get_auth_url()
        return {"oauth_url": auth_url}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/oauth-data")
async def get_bluesky_oauth_data():
    """Get Bluesky OAuth provider metadata."""
    _require_bluesky_oauth()
    try:
        data = bluesky_oauth.get_oauth_app_data()
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/access-token")
async def get_bluesky_access_token(request: Request):
    """Exchange authorization code for access token."""
    _require_bluesky_oauth()
    try:
        token = bluesky_oauth.get_token(request)
        return {"access_token": token}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
