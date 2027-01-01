# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LogsPatternsQueryType(ModelSimple):
    """
    Type of the logs patterns query resource.

    :param value: If omitted defaults to "logs_patterns_query". Must be one of ["logs_patterns_query"].
    :type value: str
    """

    allowed_values = {
        "logs_patterns_query",
    }
    LOGS_PATTERNS_QUERY: ClassVar["LogsPatternsQueryType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LogsPatternsQueryType.LOGS_PATTERNS_QUERY = LogsPatternsQueryType("logs_patterns_query")
