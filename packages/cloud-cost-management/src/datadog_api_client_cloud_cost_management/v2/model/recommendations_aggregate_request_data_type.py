# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RecommendationsAggregateRequestDataType(ModelSimple):
    """
    Cost recommendations aggregate request resource type.

    :param value: If omitted defaults to "recommendations_aggregate_request". Must be one of ["recommendations_aggregate_request"].
    :type value: str
    """

    allowed_values = {
        "recommendations_aggregate_request",
    }
    RECOMMENDATIONS_AGGREGATE_REQUEST: ClassVar["RecommendationsAggregateRequestDataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RecommendationsAggregateRequestDataType.RECOMMENDATIONS_AGGREGATE_REQUEST = RecommendationsAggregateRequestDataType(
    "recommendations_aggregate_request"
)
