"""
Performance validator
"""
from .base import ResponseValidator, TestResult


class ResponseTimeValidator(ResponseValidator):
    """Validates response time"""

    def __init__(self, max_response_time: float = 5.0):
        """
        Initialize validator

        Args:
            max_response_time: Maximum acceptable response time in seconds
        """
        self.max_response_time = max_response_time

    def validate(self, response, test_case, result: TestResult) -> None:
        """Validate response time is acceptable"""
        response_time = response.elapsed.total_seconds()
        result.response_time = response_time

        if response_time > self.max_response_time:
            result.add_warning(
                f"Slow response: {response_time:.2f}s (max: {self.max_response_time}s)"
            )
