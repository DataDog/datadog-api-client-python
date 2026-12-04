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
    from datadog_api_client_ai_gateway.v2.model.ai_gateway_budget_instance_capacity_override_attributes import (
        AiGatewayBudgetInstanceCapacityOverrideAttributes,
    )
    from datadog_api_client_ai_gateway.v2.model.ai_gateway_budget_instance_type import AiGatewayBudgetInstanceType


class AiGatewayBudgetInstanceCapacityOverrideData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_gateway.v2.model.ai_gateway_budget_instance_capacity_override_attributes import (
            AiGatewayBudgetInstanceCapacityOverrideAttributes,
        )
        from datadog_api_client_ai_gateway.v2.model.ai_gateway_budget_instance_type import AiGatewayBudgetInstanceType

        return {
            "attributes": (AiGatewayBudgetInstanceCapacityOverrideAttributes,),
            "type": (AiGatewayBudgetInstanceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: AiGatewayBudgetInstanceCapacityOverrideAttributes,
        type: AiGatewayBudgetInstanceType,
        **kwargs,
    ):
        """
        Data used to override one budget instance's active-period capacity.

        :param attributes: Attributes used to override one budget instance's active-period capacity.
        :type attributes: AiGatewayBudgetInstanceCapacityOverrideAttributes

        :param type: Budget instance counter resource type.
        :type type: AiGatewayBudgetInstanceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
