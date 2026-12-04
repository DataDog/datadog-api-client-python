# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RUMRetentionFilterRecommendationType(ModelSimple):
    """
    The resource type for a RUM retention filter recommendation.

    :param value: If omitted defaults to "rum_retention_filter_recommendation". Must be one of ["rum_retention_filter_recommendation"].
    :type value: str
    """

    allowed_values = {
        "rum_retention_filter_recommendation",
    }
    RUM_RETENTION_FILTER_RECOMMENDATION: ClassVar["RUMRetentionFilterRecommendationType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RUMRetentionFilterRecommendationType.RUM_RETENTION_FILTER_RECOMMENDATION = RUMRetentionFilterRecommendationType(
    "rum_retention_filter_recommendation"
)
