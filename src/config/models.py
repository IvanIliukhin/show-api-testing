"""
Data models for API configuration
"""
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any


@dataclass
class FieldConfig:
    """Configuration for a field in API request/response"""
    name: str
    type: str  # string, integer, boolean, array, object
    required: bool = True
    min_length: Optional[int] = None
    max_length: Optional[int] = None
    min_value: Optional[int] = None
    max_value: Optional[int] = None
    pattern: Optional[str] = None
    enum: Optional[List[Any]] = None
    default: Optional[Any] = None


@dataclass
class MethodConfig:
    """Configuration for HTTP method"""
    type: str  # GET, POST, PUT, DELETE, PATCH
    path: str = ""
    description: str = ""
    expected_status: int = 200
    required_fields: List[FieldConfig] = field(default_factory=list)
    optional_fields: List[FieldConfig] = field(default_factory=list)
    response_fields: List[FieldConfig] = field(default_factory=list)
    query_params: List[FieldConfig] = field(default_factory=list)
    headers: Dict[str, str] = field(default_factory=dict)


@dataclass
class EndpointConfig:
    """Configuration for API endpoint"""
    name: str
    path: str
    methods: List[MethodConfig] = field(default_factory=list)

    def get_method(self, method_type: str) -> Optional[MethodConfig]:
        """Get method configuration by type"""
        for method in self.methods:
            if method.type.upper() == method_type.upper():
                return method
        return None


@dataclass
class AuthConfig:
    """Authentication configuration"""
    type: str  # none, bearer, basic, api_key, oauth2
    token: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None
    api_key: Optional[str] = None
    header_name: Optional[str] = "Authorization"
    token_prefix: Optional[str] = "Bearer"


@dataclass
class APIConfig:
    """Main API configuration"""
    name: str
    base_url: str
    version: str = "v1"
    authentication: AuthConfig = field(default_factory=lambda: AuthConfig(type="none"))
    endpoints: List[EndpointConfig] = field(default_factory=list)
    timeout: int = 10
    headers: Dict[str, str] = field(default_factory=dict)
    max_response_time: float = 5.0  # seconds

    def get_endpoint(self, name: str) -> Optional[EndpointConfig]:
        """Get endpoint configuration by name"""
        for endpoint in self.endpoints:
            if endpoint.name == name:
                return endpoint
        return None
