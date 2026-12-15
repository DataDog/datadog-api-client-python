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
    from datadog_api_client_integrations.v2.model.chat_gpt_enterprise_integration_account_response_data import (
        ChatGPTEnterpriseIntegrationAccountResponseData,
    )


class ChatGPTEnterpriseIntegrationAccountResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.chat_gpt_enterprise_integration_account_response_data import (
            ChatGPTEnterpriseIntegrationAccountResponseData,
        )

        return {
            "data": (ChatGPTEnterpriseIntegrationAccountResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ChatGPTEnterpriseIntegrationAccountResponseData, **kwargs):
        """
        Response payload for a single ChatGPT Enterprise integration account.

        :param data: Data envelope of a ChatGPT Enterprise integration account, including server-assigned identity.
        :type data: ChatGPTEnterpriseIntegrationAccountResponseData
        """
        super().__init__(kwargs)

        self_.data = data
