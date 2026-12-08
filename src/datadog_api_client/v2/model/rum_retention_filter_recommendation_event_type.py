# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RUMRetentionFilterRecommendationEventType(ModelSimple):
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
    SESSION: ClassVar["RUMRetentionFilterRecommendationEventType"]
    VIEW: ClassVar["RUMRetentionFilterRecommendationEventType"]
    ACTION: ClassVar["RUMRetentionFilterRecommendationEventType"]
    ERROR: ClassVar["RUMRetentionFilterRecommendationEventType"]
    RESOURCE: ClassVar["RUMRetentionFilterRecommendationEventType"]
    LONG_TASK: ClassVar["RUMRetentionFilterRecommendationEventType"]
    VITAL: ClassVar["RUMRetentionFilterRecommendationEventType"]
    OPERATION: ClassVar["RUMRetentionFilterRecommendationEventType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RUMRetentionFilterRecommendationEventType.SESSION = RUMRetentionFilterRecommendationEventType("session")
RUMRetentionFilterRecommendationEventType.VIEW = RUMRetentionFilterRecommendationEventType("view")
RUMRetentionFilterRecommendationEventType.ACTION = RUMRetentionFilterRecommendationEventType("action")
RUMRetentionFilterRecommendationEventType.ERROR = RUMRetentionFilterRecommendationEventType("error")
RUMRetentionFilterRecommendationEventType.RESOURCE = RUMRetentionFilterRecommendationEventType("resource")
RUMRetentionFilterRecommendationEventType.LONG_TASK = RUMRetentionFilterRecommendationEventType("long_task")
RUMRetentionFilterRecommendationEventType.VITAL = RUMRetentionFilterRecommendationEventType("vital")
RUMRetentionFilterRecommendationEventType.OPERATION = RUMRetentionFilterRecommendationEventType("operation")
