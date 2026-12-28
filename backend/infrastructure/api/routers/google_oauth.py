"""Google OAuth router."""

from fastapi import APIRouter, Request, HTTPException


from domain.auth.oauth.providers.google.service import google_oauth

router = APIRouter(prefix="/auth/oauth/google", tags=["google-oauth"])


@router.get("/oauth-url")
async def get_google_oauth_url():
    """Get Google OAuth authorization URL."""
    try:
        auth_url, _ = google_oauth.get_auth_url()
        return {"oauth_url": auth_url}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/access-token")
async def get_google_access_token(request: Request):
    """Exchange authorization code for access token."""
    try:
        token = google_oauth.get_token(request)
        return {"access_token": token}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
