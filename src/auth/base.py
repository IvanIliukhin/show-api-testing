"""
Base authentication handler
"""
from abc import ABC, abstractmethod
import requests


class AuthHandler(ABC):
    """Base class for authentication handlers"""

    @abstractmethod
    def configure_session(self, session: requests.Session) -> requests.Session:
        """
        Configure requests session with authentication

        Args:
            session: requests.Session object

        Returns:
            Configured session
        """
        pass
