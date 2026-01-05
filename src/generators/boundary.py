"""
Boundary value test data generator
"""
from typing import List, Any
from .base import DataGenerator, TestCase
from ..config.models import FieldConfig, MethodConfig
import sys


class BoundaryDataGenerator(DataGenerator):
    """Generates boundary value test cases"""

    def generate_for_method(self, method_config: MethodConfig, endpoint_path: str) -> List[TestCase]:
        """Generate boundary value test cases for a method"""
        test_cases = []

        # Generate positive test case with valid data
        valid_data = self._create_valid_data(method_config.required_fields)
        test_cases.append(TestCase(
            name=f"Valid {method_config.type} request",
            method=method_config.type,
            endpoint=method_config.path,
            data=valid_data,
            expected_status=method_config.expected_status,
            description="Valid request with all required fields",
            strategy="boundary"
        ))

        # Generate boundary tests for each required field
        for field in method_config.required_fields:
            test_cases.extend(self._generate_field_boundaries(field, method_config))

        return test_cases

    def _generate_field_boundaries(self, field: FieldConfig, method_config: MethodConfig) -> List[TestCase]:
        """Generate boundary test cases for a specific field"""
        test_cases = []
        base_data = self._create_valid_data(method_config.required_fields)

        field_type = field.type.lower()

        if field_type == 'string':
            test_cases.extend(self._string_boundaries(field, base_data, method_config))
        elif field_type == 'integer':
            test_cases.extend(self._integer_boundaries(field, base_data, method_config))

        # Missing required field
        missing_data = base_data.copy()
        if field.name in missing_data:
            del missing_data[field.name]
            test_cases.append(TestCase(
                name=f"Missing required field: {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=missing_data,
                expected_status=400,
                description=f"Request without required field {field.name}",
                strategy="boundary"
            ))

        # Empty value for required field
        empty_data = base_data.copy()
        empty_value = "" if field_type == "string" else None
        empty_data[field.name] = empty_value
        test_cases.append(TestCase(
            name=f"Empty {field.name}",
            method=method_config.type,
            endpoint=method_config.path,
            data=empty_data,
            expected_status=400,
            description=f"Empty value for {field.name}",
            strategy="boundary"
        ))

        return test_cases

    def _string_boundaries(self, field: FieldConfig, base_data: dict, method_config: MethodConfig) -> List[TestCase]:
        """Generate string boundary test cases"""
        test_cases = []

        # Minimum length
        if field.min_length is not None and field.min_length > 0:
            min_data = base_data.copy()
            min_data[field.name] = 'A' * field.min_length
            test_cases.append(TestCase(
                name=f"Minimum length {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=min_data,
                expected_status=method_config.expected_status,
                description=f"Minimum length for {field.name}",
                strategy="boundary"
            ))

            # Below minimum length
            below_min_data = base_data.copy()
            below_min_data[field.name] = 'A' * (field.min_length - 1) if field.min_length > 1 else ''
            test_cases.append(TestCase(
                name=f"Below minimum length {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=below_min_data,
                expected_status=400,
                description=f"Below minimum length for {field.name}",
                strategy="boundary"
            ))

        # Maximum length
        if field.max_length is not None:
            max_data = base_data.copy()
            max_data[field.name] = 'A' * field.max_length
            test_cases.append(TestCase(
                name=f"Maximum length {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=max_data,
                expected_status=method_config.expected_status,
                description=f"Maximum length for {field.name}",
                strategy="boundary"
            ))

            # Above maximum length
            above_max_data = base_data.copy()
            above_max_data[field.name] = 'A' * (field.max_length + 1)
            test_cases.append(TestCase(
                name=f"Above maximum length {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=above_max_data,
                expected_status=400,
                description=f"Above maximum length for {field.name}",
                strategy="boundary"
            ))

        return test_cases

    def _integer_boundaries(self, field: FieldConfig, base_data: dict, method_config: MethodConfig) -> List[TestCase]:
        """Generate integer boundary test cases"""
        test_cases = []

        # Minimum value
        if field.min_value is not None:
            min_data = base_data.copy()
            min_data[field.name] = field.min_value
            test_cases.append(TestCase(
                name=f"Minimum value {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=min_data,
                expected_status=method_config.expected_status,
                description=f"Minimum value for {field.name}",
                strategy="boundary"
            ))

            # Below minimum
            below_min_data = base_data.copy()
            below_min_data[field.name] = field.min_value - 1
            test_cases.append(TestCase(
                name=f"Below minimum value {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=below_min_data,
                expected_status=400,
                description=f"Below minimum value for {field.name}",
                strategy="boundary"
            ))

        # Maximum value
        if field.max_value is not None:
            max_data = base_data.copy()
            max_data[field.name] = field.max_value
            test_cases.append(TestCase(
                name=f"Maximum value {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=max_data,
                expected_status=method_config.expected_status,
                description=f"Maximum value for {field.name}",
                strategy="boundary"
            ))

            # Above maximum
            above_max_data = base_data.copy()
            above_max_data[field.name] = field.max_value + 1
            test_cases.append(TestCase(
                name=f"Above maximum value {field.name}",
                method=method_config.type,
                endpoint=method_config.path,
                data=above_max_data,
                expected_status=400,
                description=f"Above maximum value for {field.name}",
                strategy="boundary"
            ))

        # Zero value
        zero_data = base_data.copy()
        zero_data[field.name] = 0
        expected_status = method_config.expected_status if (field.min_value is None or field.min_value <= 0) else 400
        test_cases.append(TestCase(
            name=f"Zero value {field.name}",
            method=method_config.type,
            endpoint=method_config.path,
            data=zero_data,
            expected_status=expected_status,
            description=f"Zero value for {field.name}",
            strategy="boundary"
        ))

        # Negative value
        negative_data = base_data.copy()
        negative_data[field.name] = -1
        expected_status = method_config.expected_status if (field.min_value is None or field.min_value < 0) else 400
        test_cases.append(TestCase(
            name=f"Negative value {field.name}",
            method=method_config.type,
            endpoint=method_config.path,
            data=negative_data,
            expected_status=expected_status,
            description=f"Negative value for {field.name}",
            strategy="boundary"
        ))

        # Very large value
        large_data = base_data.copy()
        large_data[field.name] = sys.maxsize
        expected_status = method_config.expected_status if (field.max_value is None or field.max_value >= sys.maxsize) else 400
        test_cases.append(TestCase(
            name=f"Very large value {field.name}",
            method=method_config.type,
            endpoint=method_config.path,
            data=large_data,
            expected_status=expected_status,
            description=f"Very large value for {field.name}",
            strategy="boundary"
        ))

        return test_cases
