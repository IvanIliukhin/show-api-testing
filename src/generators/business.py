"""
Business logic test data generator
"""
from typing import List
from .base import DataGenerator, TestCase
from ..config.models import FieldConfig, MethodConfig


class BusinessLogicGenerator(DataGenerator):
    """Generates business logic test cases"""

    def generate_for_method(self, method_config: MethodConfig, endpoint_path: str) -> List[TestCase]:
        """Generate business logic test cases for a method"""
        test_cases = []

        # Duplicate creation test
        if method_config.type.upper() == 'POST':
            valid_data = self._create_valid_data(method_config.required_fields)
            test_cases.append(TestCase(
                name="Duplicate entity creation",
                method=method_config.type,
                endpoint=method_config.path,
                data=valid_data,
                expected_status=method_config.expected_status,
                description="Test creating duplicate entities",
                strategy="business"
            ))

        # Update with same data
        if method_config.type.upper() in ['PUT', 'PATCH']:
            valid_data = self._create_valid_data(method_config.required_fields)
            test_cases.append(TestCase(
                name="Update with identical data",
                method=method_config.type,
                endpoint=method_config.path,
                data=valid_data,
                expected_status=method_config.expected_status,
                description="Test updating with same data",
                strategy="business"
            ))

        # Valid business scenario
        valid_data = self._create_valid_data(method_config.required_fields)
        test_cases.append(TestCase(
            name=f"Valid business scenario {method_config.type}",
            method=method_config.type,
            endpoint=method_config.path,
            data=valid_data,
            expected_status=method_config.expected_status,
            description=f"Standard valid business use case for {method_config.type}",
            strategy="business"
        ))

        return test_cases
