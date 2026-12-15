# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_integrations.v2.model.anthropic_usage_and_costs_integration_account_bearer_token_auth_type import (
        AnthropicUsageAndCostsIntegrationAccountBearerTokenAuthType,
    )


class AnthropicUsageAndCostsIntegrationAccountBearerTokenAuthUpdate(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.anthropic_usage_and_costs_integration_account_bearer_token_auth_type import (
            AnthropicUsageAndCostsIntegrationAccountBearerTokenAuthType,
        )

        return {
            "auth_type": (AnthropicUsageAndCostsIntegrationAccountBearerTokenAuthType,),
            "token": (str,),
        }

    attribute_map = {
        "auth_type": "auth_type",
        "token": "token",
    }

    def __init__(
        self_,
        auth_type: AnthropicUsageAndCostsIntegrationAccountBearerTokenAuthType,
        token: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Bearer token authentication. Use an Anthropic Admin API key (Platform plan) or an Analytics API key with the ``read:analytics`` scope (Enterprise plan). An invalid key, or an Analytics key without the ``read:analytics`` scope, is rejected with a ``422`` response. Only the provided fields are changed. To keep the stored token, omit ``token``.

        :param auth_type: The authentication method type.
        :type auth_type: AnthropicUsageAndCostsIntegrationAccountBearerTokenAuthType

        :param token: Anthropic Admin API key with permission to read usage and cost data, or an Analytics API key with the ``read:analytics`` scope. Generate an Admin API key in the Anthropic Console under **Settings > Admin Keys**.
        :type token: str, optional
        """
        if token is not unset:
            kwargs["token"] = token
        super().__init__(kwargs)

        self_.auth_type = auth_type
