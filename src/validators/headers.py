"""
Header validator
"""
from .base import ResponseValidator, TestResult
from typing import List


class HeaderValidator(ResponseValidator):
    """Validates response headers"""

    def __init__(self, required_headers: List[str] = None):
        """
        Initialize validator

        Args:
            required_headers: List of required header names
        """
        self.required_headers = required_headers or ['Content-Type']

    def validate(self, response, test_case, result: TestResult) -> None:
        """Validate required headers are present"""
        for header in self.required_headers:
            if header not in response.headers:
                result.add_warning(f"Missing recommended header: {header}")

        # Check Content-Type for JSON APIs
        content_type = response.headers.get('Content-Type', '')
        if response.status_code in [200, 201] and 'json' not in content_type.lower():
            # Only warning, not failure
            result.add_warning(f"Unexpected Content-Type: {content_type}")
