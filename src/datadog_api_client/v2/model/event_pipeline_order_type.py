# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class EventPipelineOrderType(ModelSimple):
    """
    The type of the resource. The value should always be `event_pipeline_order`.

    :param value: If omitted defaults to "event_pipeline_order". Must be one of ["event_pipeline_order"].
    :type value: str
    """

    allowed_values = {
        "event_pipeline_order",
    }
    EVENT_PIPELINE_ORDER: ClassVar["EventPipelineOrderType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


EventPipelineOrderType.EVENT_PIPELINE_ORDER = EventPipelineOrderType("event_pipeline_order")
