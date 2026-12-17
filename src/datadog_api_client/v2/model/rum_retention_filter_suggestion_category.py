# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RUMRetentionFilterSuggestionCategory(ModelSimple):
    """
    The category that the suggestion appears under.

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
    DYNAMIC_SESSION_SAMPLING: ClassVar["RUMRetentionFilterSuggestionCategory"]
    ERRORS: ClassVar["RUMRetentionFilterSuggestionCategory"]
    SLOW_PERFORMANCE: ClassVar["RUMRetentionFilterSuggestionCategory"]
    USER_ACTIVITY: ClassVar["RUMRetentionFilterSuggestionCategory"]
    ADDED_ON_PRODUCTS: ClassVar["RUMRetentionFilterSuggestionCategory"]
    SPECIFIC_VERSIONS: ClassVar["RUMRetentionFilterSuggestionCategory"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RUMRetentionFilterSuggestionCategory.DYNAMIC_SESSION_SAMPLING = RUMRetentionFilterSuggestionCategory(
    "dynamic-session-sampling"
)
RUMRetentionFilterSuggestionCategory.ERRORS = RUMRetentionFilterSuggestionCategory("errors")
RUMRetentionFilterSuggestionCategory.SLOW_PERFORMANCE = RUMRetentionFilterSuggestionCategory("slow-performance")
RUMRetentionFilterSuggestionCategory.USER_ACTIVITY = RUMRetentionFilterSuggestionCategory("user-activity")
RUMRetentionFilterSuggestionCategory.ADDED_ON_PRODUCTS = RUMRetentionFilterSuggestionCategory("added-on-products")
RUMRetentionFilterSuggestionCategory.SPECIFIC_VERSIONS = RUMRetentionFilterSuggestionCategory("specific-versions")
