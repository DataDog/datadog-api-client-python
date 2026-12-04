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
    from datadog_api_client_integrations.v2.model.anthropic_usage_and_costs_integration_account_update_data import (
        AnthropicUsageAndCostsIntegrationAccountUpdateData,
    )


class AnthropicUsageAndCostsIntegrationAccountUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.anthropic_usage_and_costs_integration_account_update_data import (
            AnthropicUsageAndCostsIntegrationAccountUpdateData,
        )

        return {
            "data": (AnthropicUsageAndCostsIntegrationAccountUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: AnthropicUsageAndCostsIntegrationAccountUpdateData, **kwargs):
        """
        Request payload to update an Anthropic Usage and Costs integration account.

        :param data: Data envelope for updating an Anthropic Usage and Costs integration account.
        :type data: AnthropicUsageAndCostsIntegrationAccountUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
