"""
Realistic test data generator
"""
from typing import List
from .base import DataGenerator, TestCase
from ..config.models import FieldConfig, MethodConfig
from faker import Faker


class RealisticDataGenerator(DataGenerator):
    """Generates realistic test cases using Faker"""

    def __init__(self, locale: str = 'en_US'):
        super().__init__()
        self.faker = Faker(locale)

    def generate_for_method(self, method_config: MethodConfig, endpoint_path: str) -> List[TestCase]:
        """Generate realistic test cases for a method"""
        test_cases = []

        # Generate several realistic scenarios
        for i in range(3):
            realistic_data = {}
            for field in method_config.required_fields:
                realistic_data[field.name] = self._get_realistic_value(field)

            test_cases.append(TestCase(
                name=f"Realistic {method_config.type} scenario #{i+1}",
                method=method_config.type,
                endpoint=method_config.path,
                data=realistic_data,
                expected_status=method_config.expected_status,
                description=f"Realistic use case scenario {i+1}",
                strategy="realistic"
            ))

        return test_cases

    def _get_realistic_value(self, field: FieldConfig):
        """Get realistic value based on field name and type"""
        field_name = field.name.lower()
        field_type = field.type.lower()

        # Try to match field name patterns
        if 'email' in field_name:
            return self.faker.email()
        elif 'phone' in field_name:
            return self.faker.phone_number()
        elif 'name' in field_name:
            if 'first' in field_name:
                return self.faker.first_name()
            elif 'last' in field_name:
                return self.faker.last_name()
            else:
                return self.faker.name()
        elif 'address' in field_name:
            return self.faker.address()
        elif 'city' in field_name:
            return self.faker.city()
        elif 'country' in field_name:
            return self.faker.country()
        elif 'company' in field_name:
            return self.faker.company()
        elif 'title' in field_name:
            return self.faker.sentence(nb_words=6).rstrip('.')
        elif 'body' in field_name or 'content' in field_name or 'description' in field_name:
            return self.faker.paragraph(nb_sentences=3)
        elif 'url' in field_name or 'website' in field_name:
            return self.faker.url()
        elif 'date' in field_name:
            return self.faker.date()
        elif 'time' in field_name:
            return self.faker.time()
        elif field_type == 'string':
            return self.faker.text(max_nb_chars=50)
        elif field_type == 'integer':
            if field.min_value is not None and field.max_value is not None:
                return self.faker.random_int(min=field.min_value, max=field.max_value)
            elif field.min_value is not None:
                return self.faker.random_int(min=field.min_value, max=field.min_value + 1000)
            else:
                return self.faker.random_int(min=1, max=100)
        elif field_type == 'boolean':
            return self.faker.boolean()
        else:
            return self._get_valid_value(field)
