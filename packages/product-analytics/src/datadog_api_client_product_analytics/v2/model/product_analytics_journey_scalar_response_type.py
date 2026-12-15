# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ProductAnalyticsJourneyScalarResponseType(ModelSimple):
    """
    The resource type identifier for a journey scalar response.

    :param value: If omitted defaults to "journey_scalar_response". Must be one of ["journey_scalar_response"].
    :type value: str
    """

    allowed_values = {
        "journey_scalar_response",
    }
    JOURNEY_SCALAR_RESPONSE: ClassVar["ProductAnalyticsJourneyScalarResponseType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ProductAnalyticsJourneyScalarResponseType.JOURNEY_SCALAR_RESPONSE = ProductAnalyticsJourneyScalarResponseType(
    "journey_scalar_response"
)
