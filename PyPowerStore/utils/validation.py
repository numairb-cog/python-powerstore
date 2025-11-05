# Copyright: (c) 2024, Dell Technologies

"""Input validation utilities for PowerStore"""

import re
from typing import Any, Dict, List


def validate_string_parameter(
    value: str, param_name: str, max_length: int = 255, allowed_pattern: str = None
) -> str:
    """Validate and sanitize string parameters

    :param value: The string value to validate
    :type value: str
    :param param_name: Name of the parameter for error messages
    :type param_name: str
    :param max_length: Maximum allowed length
    :type max_length: int
    :param allowed_pattern: Optional regex pattern for validation
    :type allowed_pattern: str
    :return: The validated string
    :rtype: str
    :raises ValueError: If validation fails
    """
    if not isinstance(value, str):
        raise ValueError(f"{param_name} must be a string")

    if len(value) > max_length:
        raise ValueError(f"{param_name} exceeds maximum length of {max_length}")

    if allowed_pattern and not re.match(allowed_pattern, value):
        raise ValueError(f"{param_name} contains invalid characters")

    return value


def validate_dict_keys(
    data: Dict[str, Any], allowed_keys: List[str], param_name: str
) -> None:
    """Validate that dictionary only contains allowed keys

    :param data: Dictionary to validate
    :type data: Dict[str, Any]
    :param allowed_keys: List of allowed keys
    :type allowed_keys: List[str]
    :param param_name: Name of the parameter for error messages
    :type param_name: str
    :raises ValueError: If invalid keys are found
    """
    invalid_keys = set(data.keys()) - set(allowed_keys)
    if invalid_keys:
        raise ValueError(f"{param_name} contains invalid keys: {invalid_keys}")
