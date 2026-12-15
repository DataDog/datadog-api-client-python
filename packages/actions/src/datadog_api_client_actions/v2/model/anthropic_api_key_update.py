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
    from datadog_api_client_actions.v2.model.anthropic_api_key_update_api_token import AnthropicAPIKeyUpdateApiToken
    from datadog_api_client_actions.v2.model.anthropic_api_key_type import AnthropicAPIKeyType
    from datadog_api_client_actions.v2.model.action_connection_aws_secrets_manager_reference import (
        ActionConnectionAWSSecretsManagerReference,
    )


class AnthropicAPIKeyUpdate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.anthropic_api_key_update_api_token import AnthropicAPIKeyUpdateApiToken
        from datadog_api_client_actions.v2.model.anthropic_api_key_type import AnthropicAPIKeyType

        return {
            "api_token": (AnthropicAPIKeyUpdateApiToken,),
            "type": (AnthropicAPIKeyType,),
        }

    attribute_map = {
        "api_token": "api_token",
        "type": "type",
    }

    def __init__(
        self_,
        type: AnthropicAPIKeyType,
        api_token: Union[
            AnthropicAPIKeyUpdateApiToken, str, ActionConnectionAWSSecretsManagerReference, UnsetType
        ] = unset,
        **kwargs,
    ):
        """
        The definition of the ``AnthropicAPIKey`` object.

        :param api_token: The ``AnthropicAPIKeyUpdate`` ``api_token``.
        :type api_token: AnthropicAPIKeyUpdateApiToken, optional

        :param type: The definition of the ``AnthropicAPIKey`` object.
        :type type: AnthropicAPIKeyType
        """
        if api_token is not unset:
            kwargs["api_token"] = api_token
        super().__init__(kwargs)

        self_.type = type
