"""
Base classes for data generation
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
from ..config.models import FieldConfig, MethodConfig


@dataclass
class TestCase:
    """Represents a single test case"""
    name: str
    method: str  # HTTP method
    endpoint: str
    data: Dict[str, Any] = field(default_factory=dict)
    expected_status: int = 200
    description: str = ""
    strategy: str = ""
    headers: Dict[str, str] = field(default_factory=dict)
    query_params: Dict[str, Any] = field(default_factory=dict)


class DataGenerator(ABC):
    """Base class for test data generators"""

    def __init__(self):
        self.test_cases: List[TestCase] = []

    @abstractmethod
    def generate_for_method(self, method_config: MethodConfig, endpoint_path: str) -> List[TestCase]:
        """Generate test cases for a specific HTTP method"""
        pass

    def _create_valid_data(self, fields: List[FieldConfig]) -> Dict[str, Any]:
        """Create valid data based on field configurations"""
        data = {}
        for field_config in fields:
            data[field_config.name] = self._get_valid_value(field_config)
        return data

    def _get_valid_value(self, field_config: FieldConfig) -> Any:
        """Get a valid value for a field based on its type"""
        if field_config.default is not None:
            return field_config.default

        if field_config.enum:
            return field_config.enum[0]

        field_type = field_config.type.lower()

        if field_type == 'string':
            if field_config.min_length:
                return 'A' * field_config.min_length
            return 'Test value'
        elif field_type == 'integer':
            if field_config.min_value is not None:
                return field_config.min_value
            return 1
        elif field_type == 'boolean':
            return True
        elif field_type == 'array':
            return []
        elif field_type == 'object':
            return {}
        else:
            return None
