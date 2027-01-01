# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class PatternListStreamDataSource(ModelSimple):
    """
    Data source for pattern-clustered list stream queries.

    :param value: Must be one of ["event_pattern_stream", "security_runtime_pattern_stream"].
    :type value: str
    """

    allowed_values = {
        "event_pattern_stream",
        "security_runtime_pattern_stream",
    }
    EVENT_PATTERN_STREAM: ClassVar["PatternListStreamDataSource"]
    SECURITY_RUNTIME_PATTERN_STREAM: ClassVar["PatternListStreamDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


PatternListStreamDataSource.EVENT_PATTERN_STREAM = PatternListStreamDataSource("event_pattern_stream")
PatternListStreamDataSource.SECURITY_RUNTIME_PATTERN_STREAM = PatternListStreamDataSource(
    "security_runtime_pattern_stream"
)
