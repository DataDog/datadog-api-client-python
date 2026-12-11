# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class EventPipelineAggregationKeyProcessorType(ModelSimple):
    """
    Type of aggregation key processor.

    :param value: If omitted defaults to "aggregation-key-processor". Must be one of ["aggregation-key-processor"].
    :type value: str
    """

    allowed_values = {
        "aggregation-key-processor",
    }
    AGGREGATION_KEY_PROCESSOR: ClassVar["EventPipelineAggregationKeyProcessorType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


EventPipelineAggregationKeyProcessorType.AGGREGATION_KEY_PROCESSOR = EventPipelineAggregationKeyProcessorType(
    "aggregation-key-processor"
)
