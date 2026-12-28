from abc import ABC, abstractmethod

from typing import Any

class OAuthInterface(ABC):

    client: Any

    @abstractmethod
    def __new__(cls) -> Any:
        pass

    @abstractmethod
    def initialize_client(self) -> Any:
        pass
    
    @abstractmethod
    def get_auth_url(self,) -> str:
        pass

    @abstractmethod
    def get_token(self, request) -> str:
        pass

    @abstractmethod
    def verify_token(self, *args, **kwargs) -> bool:
        pass


class OAuthMixin(OAuthInterface):

    def __new__(cls, *args, **kwargs):
        instance = object.__new__(cls)
        instance._OAuthMixin__client = instance.initialize_client()
        return instance

    @property
    def client(self):
        return self._OAuthMixin__client