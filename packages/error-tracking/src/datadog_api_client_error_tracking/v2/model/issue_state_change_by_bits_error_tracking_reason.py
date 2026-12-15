# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangeByBitsErrorTrackingReason(ModelSimple):
    """
    Why the issue state changed.

    :param value: If omitted defaults to "BITS_ERROR_TRACKING". Must be one of ["BITS_ERROR_TRACKING"].
    :type value: str
    """

    allowed_values = {
        "BITS_ERROR_TRACKING",
    }
    BITS_ERROR_TRACKING: ClassVar["IssueStateChangeByBitsErrorTrackingReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangeByBitsErrorTrackingReason.BITS_ERROR_TRACKING = IssueStateChangeByBitsErrorTrackingReason(
    "BITS_ERROR_TRACKING"
)
