"""
Status code validator
"""
from .base import ResponseValidator, TestResult


class StatusCodeValidator(ResponseValidator):
    """Validates HTTP status codes"""

    def validate(self, response, test_case, result: TestResult) -> None:
        """Validate status code matches expected"""
        result.actual_status = response.status_code
        result.expected_status = test_case.expected_status

        if response.status_code != test_case.expected_status:
            result.add_failure(
                f"Status code mismatch: expected {test_case.expected_status}, "
                f"got {response.status_code}"
            )
        else:
            # Status code is correct, but don't mark as passed yet (other validators may fail)
            pass
