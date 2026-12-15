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
    from datadog_api_client.v2.model.azure_open_ai_integration_account_response_data import (
        AzureOpenAIIntegrationAccountResponseData,
    )


class AzureOpenAIIntegrationAccountResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.azure_open_ai_integration_account_response_data import (
            AzureOpenAIIntegrationAccountResponseData,
        )

        return {
            "data": (AzureOpenAIIntegrationAccountResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: AzureOpenAIIntegrationAccountResponseData, **kwargs):
        """
        Response payload for a single Azure OpenAI integration account.

        :param data: Data envelope of an Azure OpenAI integration account, including server-assigned identity.
        :type data: AzureOpenAIIntegrationAccountResponseData
        """
        super().__init__(kwargs)

        self_.data = data
