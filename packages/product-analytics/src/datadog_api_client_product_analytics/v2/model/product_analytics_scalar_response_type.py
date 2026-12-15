# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ProductAnalyticsScalarResponseType(ModelSimple):
    """
    The resource type identifier for a scalar analytics response.

    :param value: If omitted defaults to "scalar_response". Must be one of ["scalar_response"].
    :type value: str
    """

    allowed_values = {
        "scalar_response",
    }
    SCALAR_RESPONSE: ClassVar["ProductAnalyticsScalarResponseType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ProductAnalyticsScalarResponseType.SCALAR_RESPONSE = ProductAnalyticsScalarResponseType("scalar_response")
