# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.azure_open_ai_integration_account_authentication_request import (
        AzureOpenAIIntegrationAccountAuthenticationRequest,
    )
    from datadog_api_client.v2.model.azure_open_ai_integration_account_settings_request import (
        AzureOpenAIIntegrationAccountSettingsRequest,
    )
    from datadog_api_client.v2.model.azure_open_ai_integration_account_bearer_token_auth_request import (
        AzureOpenAIIntegrationAccountBearerTokenAuthRequest,
    )


class AzureOpenAIIntegrationAccountCreateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.azure_open_ai_integration_account_authentication_request import (
            AzureOpenAIIntegrationAccountAuthenticationRequest,
        )
        from datadog_api_client.v2.model.azure_open_ai_integration_account_settings_request import (
            AzureOpenAIIntegrationAccountSettingsRequest,
        )

        return {
            "authentication": (AzureOpenAIIntegrationAccountAuthenticationRequest,),
            "name": (str,),
            "settings": (AzureOpenAIIntegrationAccountSettingsRequest,),
        }

    attribute_map = {
        "authentication": "authentication",
        "name": "name",
        "settings": "settings",
    }

    def __init__(
        self_,
        authentication: Union[
            AzureOpenAIIntegrationAccountAuthenticationRequest, AzureOpenAIIntegrationAccountBearerTokenAuthRequest
        ],
        name: str,
        settings: AzureOpenAIIntegrationAccountSettingsRequest,
        **kwargs,
    ):
        """
        Writable attributes used to create an Azure OpenAI integration account.

        :param authentication: Authentication for creating the Azure OpenAI integration account. Exactly one method is set.
        :type authentication: AzureOpenAIIntegrationAccountAuthenticationRequest

        :param name: Human-readable name of the Azure OpenAI integration account.
        :type name: str

        :param settings: Settings for creating the Azure OpenAI integration account.
        :type settings: AzureOpenAIIntegrationAccountSettingsRequest
        """
        super().__init__(kwargs)

        self_.authentication = authentication
        self_.name = name
        self_.settings = settings
