import httpx

from fastapi import HTTPException

from google_auth_oauthlib.flow import Flow

from domain.auth.oauth.interface import OAuthMixin

class OAuthService(OAuthMixin):

    def initialize_client(self,):

        return Flow.from_client_secrets_file(
            'domain/auth/oauth/providers/google/client_secret.json',
            scopes=[
                'openid', 
                'https://www.googleapis.com/auth/userinfo.email', 
                'https://www.googleapis.com/auth/userinfo.profile'
            ],
            redirect_uri='auth/oauth/google/access-token'
        )

    def get_auth_url(self,):
        return self.client.authorization_url()

    def get_token(self, request):
        code = request.query_params.code
        return self.client.fetch_token(code=code)

    async def verify_token(self, access_token: str) -> bool:
        async with httpx.AsyncClient() as http:
            response = await http.get(
                "https://googleapis.com",
                headers={"Authorization": f"Bearer {access_token}"},
            )

        if response.status_code != 200:
            raise HTTPException(status_code=401, detail="Google отклонил токен")

        # Возвращает dict с полями: sub (уникальный ID), email, name, picture
        return response.json()


google_oauth = OAuthService()