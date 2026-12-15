# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangeByAutoResolveUndetectedRecommendationsReason(ModelSimple):
    """
    Why the issue state changed.

    :param value: If omitted defaults to "AUTO_RESOLVE_UNDETECTED_RECOMMENDATIONS". Must be one of ["AUTO_RESOLVE_UNDETECTED_RECOMMENDATIONS"].
    :type value: str
    """

    allowed_values = {
        "AUTO_RESOLVE_UNDETECTED_RECOMMENDATIONS",
    }
    AUTO_RESOLVE_UNDETECTED_RECOMMENDATIONS: ClassVar["IssueStateChangeByAutoResolveUndetectedRecommendationsReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangeByAutoResolveUndetectedRecommendationsReason.AUTO_RESOLVE_UNDETECTED_RECOMMENDATIONS = (
    IssueStateChangeByAutoResolveUndetectedRecommendationsReason("AUTO_RESOLVE_UNDETECTED_RECOMMENDATIONS")
)
