# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ErrorTrackingSkipReasonSeverity(ModelSimple):
    """
    Whether the skip reason indicates a problem to fix or expected behavior.

    :param value: Must be one of ["needs_attention", "by_design"].
    :type value: str
    """

    allowed_values = {
        "needs_attention",
        "by_design",
    }
    NEEDS_ATTENTION: ClassVar["ErrorTrackingSkipReasonSeverity"]
    BY_DESIGN: ClassVar["ErrorTrackingSkipReasonSeverity"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ErrorTrackingSkipReasonSeverity.NEEDS_ATTENTION = ErrorTrackingSkipReasonSeverity("needs_attention")
ErrorTrackingSkipReasonSeverity.BY_DESIGN = ErrorTrackingSkipReasonSeverity("by_design")
