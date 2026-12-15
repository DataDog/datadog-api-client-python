# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ProductAnalyticsSankeyResponseType(ModelSimple):
    """
    The resource type identifier for a Sankey response.

    :param value: If omitted defaults to "sankey_response". Must be one of ["sankey_response"].
    :type value: str
    """

    allowed_values = {
        "sankey_response",
    }
    SANKEY_RESPONSE: ClassVar["ProductAnalyticsSankeyResponseType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ProductAnalyticsSankeyResponseType.SANKEY_RESPONSE = ProductAnalyticsSankeyResponseType("sankey_response")
