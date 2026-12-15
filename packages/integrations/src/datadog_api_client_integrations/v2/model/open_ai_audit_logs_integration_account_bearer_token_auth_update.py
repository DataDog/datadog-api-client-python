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
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_bearer_token_auth_type import (
        OpenAIAuditLogsIntegrationAccountBearerTokenAuthType,
    )


class OpenAIAuditLogsIntegrationAccountBearerTokenAuthUpdate(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_bearer_token_auth_type import (
            OpenAIAuditLogsIntegrationAccountBearerTokenAuthType,
        )

        return {
            "auth_type": (OpenAIAuditLogsIntegrationAccountBearerTokenAuthType,),
            "token": (str,),
        }

    attribute_map = {
        "auth_type": "auth_type",
        "token": "token",
    }

    def __init__(
        self_,
        auth_type: OpenAIAuditLogsIntegrationAccountBearerTokenAuthType,
        token: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Bearer token authentication. Only the provided fields are changed. To keep the stored token, omit ``token``.

        :param auth_type: The authentication method type.
        :type auth_type: OpenAIAuditLogsIntegrationAccountBearerTokenAuthType

        :param token: OpenAI Admin API key (prefix ``sk-admin-`` ) created by an organization owner in the OpenAI Platform under **Organization settings > Admin keys**. An invalid, revoked, or project API key, or a key without organization owner access, is rejected with a ``422`` response.
        :type token: str, optional
        """
        if token is not unset:
            kwargs["token"] = token
        super().__init__(kwargs)

        self_.auth_type = auth_type
