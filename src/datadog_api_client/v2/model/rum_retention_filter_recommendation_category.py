# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RUMRetentionFilterRecommendationCategory(ModelSimple):
    """
    The category in which the recommendation is displayed.

    :param value: Must be one of ["dynamic-session-sampling", "errors", "slow-performance", "user-activity", "added-on-products", "specific-versions"].
    :type value: str
    """

    allowed_values = {
        "dynamic-session-sampling",
        "errors",
        "slow-performance",
        "user-activity",
        "added-on-products",
        "specific-versions",
    }
    DYNAMIC_SESSION_SAMPLING: ClassVar["RUMRetentionFilterRecommendationCategory"]
    ERRORS: ClassVar["RUMRetentionFilterRecommendationCategory"]
    SLOW_PERFORMANCE: ClassVar["RUMRetentionFilterRecommendationCategory"]
    USER_ACTIVITY: ClassVar["RUMRetentionFilterRecommendationCategory"]
    ADDED_ON_PRODUCTS: ClassVar["RUMRetentionFilterRecommendationCategory"]
    SPECIFIC_VERSIONS: ClassVar["RUMRetentionFilterRecommendationCategory"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RUMRetentionFilterRecommendationCategory.DYNAMIC_SESSION_SAMPLING = RUMRetentionFilterRecommendationCategory(
    "dynamic-session-sampling"
)
RUMRetentionFilterRecommendationCategory.ERRORS = RUMRetentionFilterRecommendationCategory("errors")
RUMRetentionFilterRecommendationCategory.SLOW_PERFORMANCE = RUMRetentionFilterRecommendationCategory("slow-performance")
RUMRetentionFilterRecommendationCategory.USER_ACTIVITY = RUMRetentionFilterRecommendationCategory("user-activity")
RUMRetentionFilterRecommendationCategory.ADDED_ON_PRODUCTS = RUMRetentionFilterRecommendationCategory(
    "added-on-products"
)
RUMRetentionFilterRecommendationCategory.SPECIFIC_VERSIONS = RUMRetentionFilterRecommendationCategory(
    "specific-versions"
)
