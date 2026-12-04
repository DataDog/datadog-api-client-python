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
    from datadog_api_client_integrations.v2.model.chat_gpt_enterprise_integration_account_bearer_token_auth_type import (
        ChatGPTEnterpriseIntegrationAccountBearerTokenAuthType,
    )


class ChatGPTEnterpriseIntegrationAccountBearerTokenAuthUpdate(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.chat_gpt_enterprise_integration_account_bearer_token_auth_type import (
            ChatGPTEnterpriseIntegrationAccountBearerTokenAuthType,
        )

        return {
            "auth_type": (ChatGPTEnterpriseIntegrationAccountBearerTokenAuthType,),
            "token": (str,),
        }

    attribute_map = {
        "auth_type": "auth_type",
        "token": "token",
    }

    def __init__(
        self_,
        auth_type: ChatGPTEnterpriseIntegrationAccountBearerTokenAuthType,
        token: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Bearer token authentication. Use an admin key with the **Costs** permission set to **Read**. Create the key in the OpenAI Admin Console of your ChatGPT Enterprise workspace, not in the API Platform admin-key console. Only the provided fields are changed. To keep the stored token, omit ``token``.

        :param auth_type: The authentication method type.
        :type auth_type: ChatGPTEnterpriseIntegrationAccountBearerTokenAuthType

        :param token: ChatGPT Enterprise admin API key with the **Costs** permission set to **Read** and every other permission category set to **None**. Create it in the `OpenAI Admin Console <https://admin.openai.com/credentials?tab=admin-keys>`_ of your ChatGPT Enterprise workspace, not in the API Platform admin-key console.
        :type token: str, optional
        """
        if token is not unset:
            kwargs["token"] = token
        super().__init__(kwargs)

        self_.auth_type = auth_type
