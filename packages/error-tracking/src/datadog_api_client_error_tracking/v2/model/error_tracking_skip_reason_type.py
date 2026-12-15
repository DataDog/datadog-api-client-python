# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ErrorTrackingSkipReasonType(ModelSimple):
    """
    Type of the skip reason resource.

    :param value: If omitted defaults to "error_tracking_skip_reason". Must be one of ["error_tracking_skip_reason"].
    :type value: str
    """

    allowed_values = {
        "error_tracking_skip_reason",
    }
    ERROR_TRACKING_SKIP_REASON: ClassVar["ErrorTrackingSkipReasonType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ErrorTrackingSkipReasonType.ERROR_TRACKING_SKIP_REASON = ErrorTrackingSkipReasonType("error_tracking_skip_reason")
