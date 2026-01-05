"""
API Key authentication
"""
import requests
from .base import AuthHandler
from ..config.models import AuthConfig


class APIKeyAuthHandler(AuthHandler):
    """API Key authentication handler"""

    def __init__(self, auth_config: AuthConfig):
        self.auth_config = auth_config

    def configure_session(self, session: requests.Session) -> requests.Session:
        """Add API key to session headers"""
        if self.auth_config.api_key and self.auth_config.header_name:
            session.headers[self.auth_config.header_name] = self.auth_config.api_key
        return session
