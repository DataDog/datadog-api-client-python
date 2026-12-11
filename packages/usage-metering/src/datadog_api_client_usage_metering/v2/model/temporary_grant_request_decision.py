# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TemporaryGrantRequestDecision(ModelSimple):
    """
    Approve the exact submitted total and expiry, or deny the request.

    :param value: Must be one of ["approved", "denied"].
    :type value: str
    """

    allowed_values = {
        "approved",
        "denied",
    }
    APPROVED: ClassVar["TemporaryGrantRequestDecision"]
    DENIED: ClassVar["TemporaryGrantRequestDecision"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TemporaryGrantRequestDecision.APPROVED = TemporaryGrantRequestDecision("approved")
TemporaryGrantRequestDecision.DENIED = TemporaryGrantRequestDecision("denied")
