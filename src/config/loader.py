"""
API Configuration Loader
Loads and validates API configurations from YAML files
"""
import yaml
from pathlib import Path
from typing import Dict, Any, List
from .models import APIConfig, EndpointConfig, MethodConfig, FieldConfig, AuthConfig
from .resolver import ConfigResolver


class APIConfigLoader:
    """Loads API configuration from YAML files"""

    def __init__(self):
        self.resolver = ConfigResolver()

    def load(self, config_path: str) -> APIConfig:
        """Load API configuration from YAML file"""
        path = Path(config_path)

        if not path.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")

        with open(path, 'r', encoding='utf-8') as f:
            raw_config = yaml.safe_load(f)

        # Resolve environment variables
        resolved_config = self.resolver.resolve(raw_config)

        # Parse and validate configuration
        return self._parse_config(resolved_config)

    def _parse_config(self, config: Dict[str, Any]) -> APIConfig:
        """Parse configuration dictionary into APIConfig object"""
        # Parse authentication
        auth_config = self._parse_auth(config.get('authentication', {}))

        # Parse endpoints
        endpoints = []
        for endpoint_data in config.get('endpoints', []):
            endpoints.append(self._parse_endpoint(endpoint_data))

        return APIConfig(
            name=config.get('name', 'Unnamed API'),
            base_url=config['base_url'],
            version=config.get('version', 'v1'),
            authentication=auth_config,
            endpoints=endpoints,
            timeout=config.get('timeout', 10),
            headers=config.get('headers', {}),
            max_response_time=config.get('max_response_time', 5.0)
        )

    def _parse_auth(self, auth_data: Dict[str, Any]) -> AuthConfig:
        """Parse authentication configuration"""
        if not auth_data:
            return AuthConfig(type="none")

        auth_type = auth_data.get('type', 'none')

        return AuthConfig(
            type=auth_type,
            token=auth_data.get('token'),
            username=auth_data.get('username'),
            password=auth_data.get('password'),
            api_key=auth_data.get('api_key'),
            header_name=auth_data.get('header_name', 'Authorization'),
            token_prefix=auth_data.get('token_prefix', 'Bearer')
        )

    def _parse_endpoint(self, endpoint_data: Dict[str, Any]) -> EndpointConfig:
        """Parse endpoint configuration"""
        methods = []
        for method_data in endpoint_data.get('methods', []):
            methods.append(self._parse_method(method_data, endpoint_data['path']))

        return EndpointConfig(
            name=endpoint_data['name'],
            path=endpoint_data['path'],
            methods=methods
        )

    def _parse_method(self, method_data: Dict[str, Any], base_path: str) -> MethodConfig:
        """Parse method configuration"""
        method_path = method_data.get('path', '')
        full_path = base_path + method_path if method_path else base_path

        required_fields = []
        for field_data in method_data.get('required_fields', []):
            required_fields.append(self._parse_field(field_data, required=True))

        optional_fields = []
        for field_data in method_data.get('optional_fields', []):
            optional_fields.append(self._parse_field(field_data, required=False))

        response_fields = []
        for field_data in method_data.get('response_fields', []):
            response_fields.append(self._parse_field(field_data, required=False))

        query_params = []
        for param_data in method_data.get('query_params', []):
            query_params.append(self._parse_field(param_data, required=False))

        return MethodConfig(
            type=method_data['type'],
            path=full_path,
            description=method_data.get('description', ''),
            expected_status=method_data.get('expected_status', 200),
            required_fields=required_fields,
            optional_fields=optional_fields,
            response_fields=response_fields,
            query_params=query_params,
            headers=method_data.get('headers', {})
        )

    def _parse_field(self, field_data: Dict[str, Any], required: bool = True) -> FieldConfig:
        """Parse field configuration"""
        return FieldConfig(
            name=field_data['name'],
            type=field_data.get('type', 'string'),
            required=required,
            min_length=field_data.get('min_length'),
            max_length=field_data.get('max_length'),
            min_value=field_data.get('min_value'),
            max_value=field_data.get('max_value'),
            pattern=field_data.get('pattern'),
            enum=field_data.get('enum'),
            default=field_data.get('default')
        )
