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
    from datadog_api_client_ai_gateway.v2.model.ai_gateway_model_pricing_custom_request_source_type import (
        AiGatewayModelPricingCustomRequestSourceType,
    )


class AiGatewayModelPricingCustomRequestSource(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_gateway.v2.model.ai_gateway_model_pricing_custom_request_source_type import (
            AiGatewayModelPricingCustomRequestSourceType,
        )

        return {
            "type": (AiGatewayModelPricingCustomRequestSourceType,),
        }

    attribute_map = {
        "type": "type",
    }

    def __init__(self_, type: AiGatewayModelPricingCustomRequestSourceType, **kwargs):
        """
        Source for a custom pricing configuration.

        :param type: Custom pricing source type.
        :type type: AiGatewayModelPricingCustomRequestSourceType
        """
        super().__init__(kwargs)

        self_.type = type
