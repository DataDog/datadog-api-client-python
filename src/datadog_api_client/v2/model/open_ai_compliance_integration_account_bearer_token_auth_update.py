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
    from datadog_api_client.v2.model.open_ai_compliance_integration_account_bearer_token_auth_type import (
        OpenAIComplianceIntegrationAccountBearerTokenAuthType,
    )


class OpenAIComplianceIntegrationAccountBearerTokenAuthUpdate(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.open_ai_compliance_integration_account_bearer_token_auth_type import (
            OpenAIComplianceIntegrationAccountBearerTokenAuthType,
        )

        return {
            "auth_type": (OpenAIComplianceIntegrationAccountBearerTokenAuthType,),
            "token": (str,),
        }

    attribute_map = {
        "auth_type": "auth_type",
        "token": "token",
    }

    def __init__(
        self_,
        auth_type: OpenAIComplianceIntegrationAccountBearerTokenAuthType,
        token: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Bearer token authentication. Only the provided fields are changed. To keep the stored token, omit ``token``.

        :param auth_type: The authentication method type.
        :type auth_type: OpenAIComplianceIntegrationAccountBearerTokenAuthType

        :param token: Admin key for the ChatGPT workspace, created in the `OpenAI Admin Console <https://admin.openai.com>`_ under **Credentials > Admin keys**. Grant the read permission for each log type you enable. When the key expires, collection stops until you update ``token``.
        :type token: str, optional
        """
        if token is not unset:
            kwargs["token"] = token
        super().__init__(kwargs)

        self_.auth_type = auth_type
