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
    from datadog_api_client_integrations.v2.model.git_hub_costs_integration_account_bearer_token_auth_type import (
        GitHubCostsIntegrationAccountBearerTokenAuthType,
    )


class GitHubCostsIntegrationAccountBearerTokenAuthUpdate(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.git_hub_costs_integration_account_bearer_token_auth_type import (
            GitHubCostsIntegrationAccountBearerTokenAuthType,
        )

        return {
            "auth_type": (GitHubCostsIntegrationAccountBearerTokenAuthType,),
            "token": (str,),
        }

    attribute_map = {
        "auth_type": "auth_type",
        "token": "token",
    }

    def __init__(
        self_,
        auth_type: GitHubCostsIntegrationAccountBearerTokenAuthType,
        token: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Bearer token authentication. Use the token type that matches ``settings.enterprise_name`` : a classic personal access token for an enterprise, or a fine-grained personal access token for an organization. Only the provided fields are changed. To keep the stored token, omit ``token``.

        :param auth_type: The authentication method type.
        :type auth_type: GitHubCostsIntegrationAccountBearerTokenAuthType

        :param token: For an enterprise, a personal access token (classic) from an Enterprise Admin user with the ``manage_billing:enterprise`` and ``read:org`` scopes. For an organization, a fine-grained personal access token owned by that organization and created by an organization owner, with the ``Administration`` organization permission set to read-only.
        :type token: str, optional
        """
        if token is not unset:
            kwargs["token"] = token
        super().__init__(kwargs)

        self_.auth_type = auth_type
