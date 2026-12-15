# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.azure_open_ai_integration_account_authentication_response import (
        AzureOpenAIIntegrationAccountAuthenticationResponse,
    )
    from datadog_api_client.v2.model.azure_open_ai_integration_account_settings_response import (
        AzureOpenAIIntegrationAccountSettingsResponse,
    )
    from datadog_api_client.v2.model.azure_open_ai_integration_account_bearer_token_auth_response import (
        AzureOpenAIIntegrationAccountBearerTokenAuthResponse,
    )


class AzureOpenAIIntegrationAccountResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.azure_open_ai_integration_account_authentication_response import (
            AzureOpenAIIntegrationAccountAuthenticationResponse,
        )
        from datadog_api_client.v2.model.azure_open_ai_integration_account_settings_response import (
            AzureOpenAIIntegrationAccountSettingsResponse,
        )

        return {
            "authentication": (AzureOpenAIIntegrationAccountAuthenticationResponse,),
            "name": (str,),
            "settings": (AzureOpenAIIntegrationAccountSettingsResponse,),
        }

    attribute_map = {
        "authentication": "authentication",
        "name": "name",
        "settings": "settings",
    }

    def __init__(
        self_,
        name: str,
        settings: AzureOpenAIIntegrationAccountSettingsResponse,
        authentication: Union[
            AzureOpenAIIntegrationAccountAuthenticationResponse,
            AzureOpenAIIntegrationAccountBearerTokenAuthResponse,
            UnsetType,
        ] = unset,
        **kwargs,
    ):
        """
        Attributes of an Azure OpenAI integration account returned in responses.

        :param authentication: Authentication configured on the Azure OpenAI integration account.
        :type authentication: AzureOpenAIIntegrationAccountAuthenticationResponse, optional

        :param name: Human-readable name of the Azure OpenAI integration account.
        :type name: str

        :param settings: Settings configured on the Azure OpenAI integration account.
        :type settings: AzureOpenAIIntegrationAccountSettingsResponse
        """
        if authentication is not unset:
            kwargs["authentication"] = authentication
        super().__init__(kwargs)

        self_.name = name
        self_.settings = settings
