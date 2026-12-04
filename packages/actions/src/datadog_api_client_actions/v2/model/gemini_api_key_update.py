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
    from datadog_api_client_actions.v2.model.gemini_api_key_update_api_key import GeminiAPIKeyUpdateApiKey
    from datadog_api_client_actions.v2.model.gemini_api_key_type import GeminiAPIKeyType
    from datadog_api_client_actions.v2.model.action_connection_aws_secrets_manager_reference import (
        ActionConnectionAWSSecretsManagerReference,
    )


class GeminiAPIKeyUpdate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.gemini_api_key_update_api_key import GeminiAPIKeyUpdateApiKey
        from datadog_api_client_actions.v2.model.gemini_api_key_type import GeminiAPIKeyType

        return {
            "api_key": (GeminiAPIKeyUpdateApiKey,),
            "type": (GeminiAPIKeyType,),
        }

    attribute_map = {
        "api_key": "api_key",
        "type": "type",
    }

    def __init__(
        self_,
        type: GeminiAPIKeyType,
        api_key: Union[GeminiAPIKeyUpdateApiKey, str, ActionConnectionAWSSecretsManagerReference, UnsetType] = unset,
        **kwargs,
    ):
        """
        The definition of the ``GeminiAPIKey`` object.

        :param api_key: The ``GeminiAPIKeyUpdate`` ``api_key``.
        :type api_key: GeminiAPIKeyUpdateApiKey, optional

        :param type: The definition of the ``GeminiAPIKey`` object.
        :type type: GeminiAPIKeyType
        """
        if api_key is not unset:
            kwargs["api_key"] = api_key
        super().__init__(kwargs)

        self_.type = type
