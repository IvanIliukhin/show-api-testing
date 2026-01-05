"""
Basic authentication
"""
import requests
from requests.auth import HTTPBasicAuth
from .base import AuthHandler
from ..config.models import AuthConfig


class BasicAuthHandler(AuthHandler):
    """Basic authentication handler"""

    def __init__(self, auth_config: AuthConfig):
        self.auth_config = auth_config

    def configure_session(self, session: requests.Session) -> requests.Session:
        """Add basic auth to session"""
        if self.auth_config.username and self.auth_config.password:
            session.auth = HTTPBasicAuth(
                self.auth_config.username,
                self.auth_config.password
            )
        return session
