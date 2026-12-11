# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class EventPipelineVrlProcessorType(ModelSimple):
    """
    Type of VRL processor.

    :param value: If omitted defaults to "vrl-processor". Must be one of ["vrl-processor"].
    :type value: str
    """

    allowed_values = {
        "vrl-processor",
    }
    VRL_PROCESSOR: ClassVar["EventPipelineVrlProcessorType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


EventPipelineVrlProcessorType.VRL_PROCESSOR = EventPipelineVrlProcessorType("vrl-processor")
