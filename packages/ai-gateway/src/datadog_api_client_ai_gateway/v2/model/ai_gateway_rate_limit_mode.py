# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AiGatewayRateLimitMode(ModelSimple):
    """
    Action taken when request rate exceeds the limit.

    :param value: Must be one of ["ALERT", "ENFORCE"].
    :type value: str
    """

    allowed_values = {
        "ALERT",
        "ENFORCE",
    }
    ALERT: ClassVar["AiGatewayRateLimitMode"]
    ENFORCE: ClassVar["AiGatewayRateLimitMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AiGatewayRateLimitMode.ALERT = AiGatewayRateLimitMode("ALERT")
AiGatewayRateLimitMode.ENFORCE = AiGatewayRateLimitMode("ENFORCE")
