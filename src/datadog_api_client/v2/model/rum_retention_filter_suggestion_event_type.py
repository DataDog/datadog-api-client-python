# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RUMRetentionFilterSuggestionEventType(ModelSimple):
    """
    The RUM event type that the suggested filter applies to.

    :param value: Must be one of ["session", "view", "action", "error", "resource", "long_task", "vital", "operation"].
    :type value: str
    """

    allowed_values = {
        "session",
        "view",
        "action",
        "error",
        "resource",
        "long_task",
        "vital",
        "operation",
    }
    SESSION: ClassVar["RUMRetentionFilterSuggestionEventType"]
    VIEW: ClassVar["RUMRetentionFilterSuggestionEventType"]
    ACTION: ClassVar["RUMRetentionFilterSuggestionEventType"]
    ERROR: ClassVar["RUMRetentionFilterSuggestionEventType"]
    RESOURCE: ClassVar["RUMRetentionFilterSuggestionEventType"]
    LONG_TASK: ClassVar["RUMRetentionFilterSuggestionEventType"]
    VITAL: ClassVar["RUMRetentionFilterSuggestionEventType"]
    OPERATION: ClassVar["RUMRetentionFilterSuggestionEventType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RUMRetentionFilterSuggestionEventType.SESSION = RUMRetentionFilterSuggestionEventType("session")
RUMRetentionFilterSuggestionEventType.VIEW = RUMRetentionFilterSuggestionEventType("view")
RUMRetentionFilterSuggestionEventType.ACTION = RUMRetentionFilterSuggestionEventType("action")
RUMRetentionFilterSuggestionEventType.ERROR = RUMRetentionFilterSuggestionEventType("error")
RUMRetentionFilterSuggestionEventType.RESOURCE = RUMRetentionFilterSuggestionEventType("resource")
RUMRetentionFilterSuggestionEventType.LONG_TASK = RUMRetentionFilterSuggestionEventType("long_task")
RUMRetentionFilterSuggestionEventType.VITAL = RUMRetentionFilterSuggestionEventType("vital")
RUMRetentionFilterSuggestionEventType.OPERATION = RUMRetentionFilterSuggestionEventType("operation")
