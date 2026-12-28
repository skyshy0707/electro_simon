import os

from atproto import AsyncClient, Client, OAuthClient
from atproto.exceptions import AtProtocolError
from domain.auth.oauth.interface import OAuthMixin
from fastapi import HTTPException


class OAuthService(OAuthMixin):

    def initialize_client(self):

        return OAuthClient.public(
            client_id=os.environ.get("BLUESKY_CLIENT_ID", "https://localhost:8000/auth/oauth/bluesky/oauth-data"),
            redirect_uri=os.environ.get("BLUESKY_REDIRECT_URI", "https://localhost:8000/auth/oauth/bluesky/access-token"),
            scope='atproto'
        )


    def get_auth_url(self,):
        return self.client.authorize('user.bsky.social')

    async def get_token(self, request):
        session = self.client.callback(request.query_params)
        profile = await self.client.session_store.get(session.did)

        return {
            "did": session.did,
            "access_token": profile.token_set.access_token,
            "refresh_token": profile.token_set.refresh_token
        }

    def get_oauth_app_data(self,):
        return self.client.client_metadata

    async def verify_token(self, did: str, access_token: str):
        # 1. Достаём сессию из библиотеки по did и проверяем, что присланный токен совпадает с реальным
        stored = await self.client.session_store.get(did)
        if not stored or stored.token_set.access_token != access_token:
            raise HTTPException(status_code=401, detail="Неверный токен или DID")

        try:
            # 2. Восстанавливаем сессию и проверяем её запросом в сервис Bluesky
            session = await self.client.restore(did)
            bsky = AsyncClient()
            return await bsky.login_oauth(session, fetch_bsky_profile=True)
        except AtProtocolError:
            raise HTTPException(status_code=401, detail="Bluesky отклонил токен")


try:
    bluesky_oauth = OAuthService()
except ValueError:
    bluesky_oauth = None