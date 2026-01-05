"""
Fuzzing test data generator
"""
import random
import string
from typing import List
from .base import DataGenerator, TestCase
from ..config.models import FieldConfig, MethodConfig


class FuzzingDataGenerator(DataGenerator):
    """Generates random fuzzing test cases"""

    def __init__(self, num_tests_per_field: int = 3):
        super().__init__()
        self.num_tests_per_field = num_tests_per_field

    def generate_for_method(self, method_config: MethodConfig, endpoint_path: str) -> List[TestCase]:
        """Generate fuzzing test cases for a method"""
        test_cases = []

        # Generate random tests for each field
        for field in method_config.required_fields:
            test_cases.extend(self._generate_random_field_tests(field, method_config))

        return test_cases

    def _generate_random_field_tests(self, field: FieldConfig, method_config: MethodConfig) -> List[TestCase]:
        """Generate random test cases for a specific field"""
        test_cases = []
        base_data = self._create_valid_data(method_config.required_fields)

        field_type = field.type.lower()

        for i in range(self.num_tests_per_field):
            random_data = base_data.copy()

            if field_type == 'string':
                random_data[field.name] = self._random_string()
            elif field_type == 'integer':
                random_data[field.name] = self._random_integer()
            elif field_type == 'boolean':
                random_data[field.name] = random.choice([True, False, "true", "false", 1, 0])

            # Determine expected status (most random data should be valid or might fail validation)
            expected_status = method_config.expected_status

            test_cases.append(TestCase(
                name=f"Random {field_type} for {field.name} #{i+1}",
                method=method_config.type,
                endpoint=method_config.path,
                data=random_data,
                expected_status=expected_status,
                description=f"Random fuzzing test for {field.name}",
                strategy="fuzzing"
            ))

        return test_cases

    def _random_string(self, min_len: int = 5, max_len: int = 50) -> str:
        """Generate random string"""
        length = random.randint(min_len, max_len)
        chars = string.ascii_letters + string.digits + string.punctuation + ' '
        return ''.join(random.choices(chars, k=length))

    def _random_integer(self, min_val: int = -1000, max_val: int = 1000) -> int:
        """Generate random integer"""
        return random.randint(min_val, max_val)
