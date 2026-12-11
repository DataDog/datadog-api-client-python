# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AiGatewayRoutingRuleFallbackStatusCode(ModelSimple):
    """
    Provider HTTP status that the routing rule falls back on, in addition to the statuses the gateway already
        retries. Only statuses the gateway otherwise returns to the caller can be listed.

    :param value: Must be one of [400, 404, 409, 413, 422].
    :type value: int
    """

    allowed_values = {
        400,
        404,
        409,
        413,
        422,
    }
    BAD_REQUEST: ClassVar["AiGatewayRoutingRuleFallbackStatusCode"]
    NOT_FOUND: ClassVar["AiGatewayRoutingRuleFallbackStatusCode"]
    CONFLICT: ClassVar["AiGatewayRoutingRuleFallbackStatusCode"]
    PAYLOAD_TOO_LARGE: ClassVar["AiGatewayRoutingRuleFallbackStatusCode"]
    UNPROCESSABLE_ENTITY: ClassVar["AiGatewayRoutingRuleFallbackStatusCode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (int,),
        }


AiGatewayRoutingRuleFallbackStatusCode.BAD_REQUEST = AiGatewayRoutingRuleFallbackStatusCode(400)
AiGatewayRoutingRuleFallbackStatusCode.NOT_FOUND = AiGatewayRoutingRuleFallbackStatusCode(404)
AiGatewayRoutingRuleFallbackStatusCode.CONFLICT = AiGatewayRoutingRuleFallbackStatusCode(409)
AiGatewayRoutingRuleFallbackStatusCode.PAYLOAD_TOO_LARGE = AiGatewayRoutingRuleFallbackStatusCode(413)
AiGatewayRoutingRuleFallbackStatusCode.UNPROCESSABLE_ENTITY = AiGatewayRoutingRuleFallbackStatusCode(422)
