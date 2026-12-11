# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_actions.v2.model.clickup_api_key_api_token import ClickupAPIKeyApiToken
    from datadog_api_client_actions.v2.model.clickup_api_key_type import ClickupAPIKeyType
    from datadog_api_client_actions.v2.model.action_connection_aws_secrets_manager_reference import (
        ActionConnectionAWSSecretsManagerReference,
    )


class ClickupAPIKey(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.clickup_api_key_api_token import ClickupAPIKeyApiToken
        from datadog_api_client_actions.v2.model.clickup_api_key_type import ClickupAPIKeyType

        return {
            "api_token": (ClickupAPIKeyApiToken,),
            "type": (ClickupAPIKeyType,),
        }

    attribute_map = {
        "api_token": "api_token",
        "type": "type",
    }

    def __init__(
        self_,
        api_token: Union[ClickupAPIKeyApiToken, str, ActionConnectionAWSSecretsManagerReference],
        type: ClickupAPIKeyType,
        **kwargs,
    ):
        """
        The definition of the ``ClickupAPIKey`` object.

        :param api_token: The ``ClickupAPIKey`` ``api_token``.
        :type api_token: ClickupAPIKeyApiToken

        :param type: The definition of the ``ClickupAPIKey`` object.
        :type type: ClickupAPIKeyType
        """
        super().__init__(kwargs)

        self_.api_token = api_token
        self_.type = type
