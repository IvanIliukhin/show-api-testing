"""
Configuration resolver for environment variables and secrets
"""
import os
import re
from typing import Any, Dict


class ConfigResolver:
    """Resolves environment variables in configuration"""

    ENV_PATTERN = re.compile(r'\$\{([^}]+)\}')

    @classmethod
    def resolve(cls, config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Resolve environment variables in configuration
        Supports ${VAR_NAME} and ${VAR_NAME:default_value} syntax
        """
        if isinstance(config, dict):
            return {key: cls.resolve(value) for key, value in config.items()}
        elif isinstance(config, list):
            return [cls.resolve(item) for item in config]
        elif isinstance(config, str):
            return cls._resolve_string(config)
        else:
            return config

    @classmethod
    def _resolve_string(cls, value: str) -> str:
        """Resolve environment variables in a string"""
        def replacer(match):
            var_expr = match.group(1)

            # Handle default value syntax: VAR_NAME:default
            if ':' in var_expr:
                var_name, default = var_expr.split(':', 1)
                return os.getenv(var_name.strip(), default.strip())
            else:
                var_value = os.getenv(var_expr.strip())
                if var_value is None:
                    raise ValueError(f"Environment variable '{var_expr}' not found and no default provided")
                return var_value

        return cls.ENV_PATTERN.sub(replacer, value)
