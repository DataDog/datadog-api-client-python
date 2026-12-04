# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RumRecoveryRequestStatus(ModelSimple):
    """
    Recovery request state.

    :param value: Must be one of ["PENDING", "PROCESSING", "COMPLETED", "FAILED", "CANCELLED", "EXPIRED"].
    :type value: str
    """

    allowed_values = {
        "PENDING",
        "PROCESSING",
        "COMPLETED",
        "FAILED",
        "CANCELLED",
        "EXPIRED",
    }
    PENDING: ClassVar["RumRecoveryRequestStatus"]
    PROCESSING: ClassVar["RumRecoveryRequestStatus"]
    COMPLETED: ClassVar["RumRecoveryRequestStatus"]
    FAILED: ClassVar["RumRecoveryRequestStatus"]
    CANCELLED: ClassVar["RumRecoveryRequestStatus"]
    EXPIRED: ClassVar["RumRecoveryRequestStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RumRecoveryRequestStatus.PENDING = RumRecoveryRequestStatus("PENDING")
RumRecoveryRequestStatus.PROCESSING = RumRecoveryRequestStatus("PROCESSING")
RumRecoveryRequestStatus.COMPLETED = RumRecoveryRequestStatus("COMPLETED")
RumRecoveryRequestStatus.FAILED = RumRecoveryRequestStatus("FAILED")
RumRecoveryRequestStatus.CANCELLED = RumRecoveryRequestStatus("CANCELLED")
RumRecoveryRequestStatus.EXPIRED = RumRecoveryRequestStatus("EXPIRED")
