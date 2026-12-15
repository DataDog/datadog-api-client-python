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
    from datadog_api_client.v2.model.azure_open_ai_integration_account_authentication_update import (
        AzureOpenAIIntegrationAccountAuthenticationUpdate,
    )
    from datadog_api_client.v2.model.azure_open_ai_integration_account_settings_update import (
        AzureOpenAIIntegrationAccountSettingsUpdate,
    )
    from datadog_api_client.v2.model.azure_open_ai_integration_account_bearer_token_auth_update import (
        AzureOpenAIIntegrationAccountBearerTokenAuthUpdate,
    )


class AzureOpenAIIntegrationAccountUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.azure_open_ai_integration_account_authentication_update import (
            AzureOpenAIIntegrationAccountAuthenticationUpdate,
        )
        from datadog_api_client.v2.model.azure_open_ai_integration_account_settings_update import (
            AzureOpenAIIntegrationAccountSettingsUpdate,
        )

        return {
            "authentication": (AzureOpenAIIntegrationAccountAuthenticationUpdate,),
            "name": (str,),
            "settings": (AzureOpenAIIntegrationAccountSettingsUpdate,),
        }

    attribute_map = {
        "authentication": "authentication",
        "name": "name",
        "settings": "settings",
    }

    def __init__(
        self_,
        authentication: Union[
            AzureOpenAIIntegrationAccountAuthenticationUpdate,
            AzureOpenAIIntegrationAccountBearerTokenAuthUpdate,
            UnsetType,
        ] = unset,
        name: Union[str, UnsetType] = unset,
        settings: Union[AzureOpenAIIntegrationAccountSettingsUpdate, UnsetType] = unset,
        **kwargs,
    ):
        """
        Writable attributes used to update an Azure OpenAI integration account. Every field is optional. Only the provided fields are changed.

        :param authentication: Authentication for updating the Azure OpenAI integration account. Exactly one method is set.
        :type authentication: AzureOpenAIIntegrationAccountAuthenticationUpdate, optional

        :param name: Human-readable name of the Azure OpenAI integration account.
        :type name: str, optional

        :param settings: Settings for updating the Azure OpenAI integration account. Only the provided fields are changed.
        :type settings: AzureOpenAIIntegrationAccountSettingsUpdate, optional
        """
        if authentication is not unset:
            kwargs["authentication"] = authentication
        if name is not unset:
            kwargs["name"] = name
        if settings is not unset:
            kwargs["settings"] = settings
        super().__init__(kwargs)
