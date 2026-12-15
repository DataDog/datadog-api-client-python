# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LLMObsPatternsClusteredPointsType(ModelSimple):
    """
    Resource type of an Agent Observability patterns clustered points response.

    :param value: If omitted defaults to "clustered_points_response". Must be one of ["clustered_points_response"].
    :type value: str
    """

    allowed_values = {
        "clustered_points_response",
    }
    CLUSTERED_POINTS_RESPONSE: ClassVar["LLMObsPatternsClusteredPointsType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LLMObsPatternsClusteredPointsType.CLUSTERED_POINTS_RESPONSE = LLMObsPatternsClusteredPointsType(
    "clustered_points_response"
)
