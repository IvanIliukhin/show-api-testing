"""
Bearer token authentication
"""
import requests
from .base import AuthHandler
from ..config.models import AuthConfig


class BearerAuthHandler(AuthHandler):
    """Bearer token authentication handler"""

    def __init__(self, auth_config: AuthConfig):
        self.auth_config = auth_config

    def configure_session(self, session: requests.Session) -> requests.Session:
        """Add Bearer token to session headers"""
        if self.auth_config.token:
            prefix = self.auth_config.token_prefix or "Bearer"
            session.headers[self.auth_config.header_name] = f"{prefix} {self.auth_config.token}"
        return session
