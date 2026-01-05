"""
Base validator classes
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List, Any, Optional
from datetime import datetime


@dataclass
class TestResult:
    """Result of a test execution"""
    test_name: str = ""
    status: str = "pending"  # pending, passed, failed, error
    expected_status: int = 200
    actual_status: int = 0
    response_time: float = 0.0
    error_message: Optional[str] = None
    failures: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    strategy: str = ""
    method: str = ""
    endpoint: str = ""

    def add_failure(self, message: str):
        """Add a validation failure"""
        self.failures.append(message)
        if self.status != "error":
            self.status = "failed"

    def add_warning(self, message: str):
        """Add a validation warning"""
        self.warnings.append(message)

    def mark_passed(self):
        """Mark test as passed"""
        if self.status != "failed" and self.status != "error":
            self.status = "passed"

    def mark_error(self, error: str):
        """Mark test as error"""
        self.status = "error"
        self.error_message = error

    def is_passed(self) -> bool:
        """Check if test passed"""
        return self.status == "passed"

    def is_defect(self) -> bool:
        """Check if test found a defect"""
        return self.status in ["failed", "error"]


class ResponseValidator(ABC):
    """Base class for response validators"""

    @abstractmethod
    def validate(self, response: Any, test_case: Any, result: TestResult) -> None:
        """
        Validate response and update result

        Args:
            response: HTTP response object
            test_case: Test case that was executed
            result: TestResult object to update
        """
        pass
