"""
Malformed/broken data generator for security and robustness testing
"""
from typing import List
from .base import DataGenerator, TestCase
from ..config.models import FieldConfig, MethodConfig


class MalformedDataGenerator(DataGenerator):
    """Generates malformed and potentially malicious test cases"""

    def generate_for_method(self, method_config: MethodConfig, endpoint_path: str) -> List[TestCase]:
        """Generate malformed test cases for a method"""
        test_cases = []

        # Generate malformed tests for each string field
        for field in method_config.required_fields:
            if field.type.lower() == 'string':
                test_cases.extend(self._generate_malformed_string_tests(field, method_config))
            elif field.type.lower() == 'integer':
                test_cases.extend(self._generate_malformed_integer_tests(field, method_config))

        return test_cases

    def _generate_malformed_string_tests(self, field: FieldConfig, method_config: MethodConfig) -> List[TestCase]:
        """Generate malformed string test cases"""
        test_cases = []
        base_data = self._create_valid_data(method_config.required_fields)

        malformed_values = [
            ("SQL injection", "'; DROP TABLE users; --", 400),
            ("XSS attack", "<script>alert('XSS')</script>", 400),
            ("Null bytes", "test\x00value", 400),
            ("Unicode overflow", "A" * 10000, 400),
            ("Special characters", "!@#$%^&*(){}[]|\\:;\"'<>?,./", method_config.expected_status),
            ("HTML tags", "<div>Test</div>", method_config.expected_status),
            ("Path traversal", "../../etc/passwd", 400),
            ("Command injection", "test; rm -rf /", 400),
            ("LDAP injection", "*)(uid=*", 400),
            ("XML injection", "<?xml version='1.0'?><!DOCTYPE foo>", 400),
        ]

        for name, value, expected_status in malformed_values:
            malformed_data = base_data.copy()
            malformed_data[field.name] = value

            test_cases.append(TestCase(
                name=f"{name} in {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=malformed_data,
                expected_status=expected_status,
                description=f"Test {name} vulnerability in {field.name}",
                strategy="malformed"
            ))

        return test_cases

    def _generate_malformed_integer_tests(self, field: FieldConfig, method_config: MethodConfig) -> List[TestCase]:
        """Generate malformed integer test cases"""
        test_cases = []
        base_data = self._create_valid_data(method_config.required_fields)

        malformed_values = [
            ("String instead of integer", "not_a_number", 400),
            ("Float instead of integer", 3.14, 400),
            ("Boolean instead of integer", True, 400),
            ("Array instead of integer", [1, 2, 3], 400),
            ("Object instead of integer", {"value": 1}, 400),
        ]

        for name, value, expected_status in malformed_values:
            malformed_data = base_data.copy()
            malformed_data[field.name] = value

            test_cases.append(TestCase(
                name=f"{name} for {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=malformed_data,
                expected_status=expected_status,
                description=f"Test type mismatch: {name} for {field.name}",
                strategy="malformed"
            ))

        return test_cases
