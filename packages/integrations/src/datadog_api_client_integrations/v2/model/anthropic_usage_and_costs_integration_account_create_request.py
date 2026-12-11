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
    from datadog_api_client_integrations.v2.model.anthropic_usage_and_costs_integration_account_create_data import (
        AnthropicUsageAndCostsIntegrationAccountCreateData,
    )


class AnthropicUsageAndCostsIntegrationAccountCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.anthropic_usage_and_costs_integration_account_create_data import (
            AnthropicUsageAndCostsIntegrationAccountCreateData,
        )

        return {
            "data": (AnthropicUsageAndCostsIntegrationAccountCreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: AnthropicUsageAndCostsIntegrationAccountCreateData, **kwargs):
        """
        Request payload to create an Anthropic Usage and Costs integration account.

        :param data: Data envelope for creating an Anthropic Usage and Costs integration account.
        :type data: AnthropicUsageAndCostsIntegrationAccountCreateData
        """
        super().__init__(kwargs)

        self_.data = data
