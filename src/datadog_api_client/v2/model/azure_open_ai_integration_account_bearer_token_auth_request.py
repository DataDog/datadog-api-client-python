# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.azure_open_ai_integration_account_bearer_token_auth_type import (
        AzureOpenAIIntegrationAccountBearerTokenAuthType,
    )


class AzureOpenAIIntegrationAccountBearerTokenAuthRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.azure_open_ai_integration_account_bearer_token_auth_type import (
            AzureOpenAIIntegrationAccountBearerTokenAuthType,
        )

        return {
            "auth_type": (AzureOpenAIIntegrationAccountBearerTokenAuthType,),
            "token": (str,),
        }

    attribute_map = {
        "auth_type": "auth_type",
        "token": "token",
    }

    def __init__(self_, auth_type: AzureOpenAIIntegrationAccountBearerTokenAuthType, token: str, **kwargs):
        """
        Bearer token authentication. Datadog uses this key to call the deployment in ``settings`` when it runs LLM Observability evaluations.

        :param auth_type: The authentication method type.
        :type auth_type: AzureOpenAIIntegrationAccountBearerTokenAuthType

        :param token: Key 1 or Key 2 of the Azure OpenAI resource, found in the Azure portal under **Resource Management > Keys and Endpoint**.
        :type token: str
        """
        super().__init__(kwargs)

        self_.auth_type = auth_type
        self_.token = token
