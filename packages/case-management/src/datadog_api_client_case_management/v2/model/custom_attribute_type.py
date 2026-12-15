# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CustomAttributeType(ModelSimple):
    """
    The data type of the custom attribute, which determines the allowed values and UI input control. `USER` attributes accept a single user UUID (`is_multi: false`).

    :param value: Must be one of ["URL", "TEXT", "NUMBER", "SELECT", "USER"].
    :type value: str
    """

    allowed_values = {
        "URL",
        "TEXT",
        "NUMBER",
        "SELECT",
        "USER",
    }
    URL: ClassVar["CustomAttributeType"]
    TEXT: ClassVar["CustomAttributeType"]
    NUMBER: ClassVar["CustomAttributeType"]
    SELECT: ClassVar["CustomAttributeType"]
    USER: ClassVar["CustomAttributeType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CustomAttributeType.URL = CustomAttributeType("URL")
CustomAttributeType.TEXT = CustomAttributeType("TEXT")
CustomAttributeType.NUMBER = CustomAttributeType("NUMBER")
CustomAttributeType.SELECT = CustomAttributeType("SELECT")
CustomAttributeType.USER = CustomAttributeType("USER")
