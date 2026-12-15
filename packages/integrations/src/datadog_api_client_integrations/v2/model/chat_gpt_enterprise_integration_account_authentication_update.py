# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class ChatGPTEnterpriseIntegrationAccountAuthenticationUpdate(ModelComposed):
    def __init__(self, **kwargs):
        """
        Authentication for updating the ChatGPT Enterprise integration account. Exactly one method is set.

        :param auth_type: The authentication method type.
        :type auth_type: ChatGPTEnterpriseIntegrationAccountBearerTokenAuthType

        :param token: ChatGPT Enterprise admin API key with the **Costs** permission set to **Read** and every other permission category set to **None**. Create it in the [OpenAI Admin Console](https://admin.openai.com/credentials?tab=admin-keys) of your ChatGPT Enterprise workspace, not in the API Platform admin-key console.
        :type token: str, optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client_integrations.v2.model.chat_gpt_enterprise_integration_account_bearer_token_auth_update import (
            ChatGPTEnterpriseIntegrationAccountBearerTokenAuthUpdate,
        )

        return {
            "oneOf": [
                ChatGPTEnterpriseIntegrationAccountBearerTokenAuthUpdate,
            ],
        }
