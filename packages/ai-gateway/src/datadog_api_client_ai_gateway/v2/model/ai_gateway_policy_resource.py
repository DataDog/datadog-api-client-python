# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_ai_gateway.v2.model.ai_gateway_policy_attributes import AiGatewayPolicyAttributes
    from datadog_api_client_ai_gateway.v2.model.ai_gateway_policy_type import AiGatewayPolicyType


class AiGatewayPolicyResource(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_gateway.v2.model.ai_gateway_policy_attributes import AiGatewayPolicyAttributes
        from datadog_api_client_ai_gateway.v2.model.ai_gateway_policy_type import AiGatewayPolicyType

        return {
            "attributes": (AiGatewayPolicyAttributes,),
            "id": (str,),
            "type": (AiGatewayPolicyType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: AiGatewayPolicyAttributes, id: str, type: AiGatewayPolicyType, **kwargs):
        """
        AI Gateway routing policy resource.

        :param attributes: Routing policy configuration.
        :type attributes: AiGatewayPolicyAttributes

        :param id: Resource identifier.
        :type id: str

        :param type: AI Gateway routing policy resource type.
        :type type: AiGatewayPolicyType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
