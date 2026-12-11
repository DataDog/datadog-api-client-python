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
    from datadog_api_client_actions.v2.model.asana_access_token_access_token import AsanaAccessTokenAccessToken
    from datadog_api_client_actions.v2.model.asana_access_token_type import AsanaAccessTokenType
    from datadog_api_client_actions.v2.model.action_connection_aws_secrets_manager_reference import (
        ActionConnectionAWSSecretsManagerReference,
    )


class AsanaAccessToken(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.asana_access_token_access_token import AsanaAccessTokenAccessToken
        from datadog_api_client_actions.v2.model.asana_access_token_type import AsanaAccessTokenType

        return {
            "access_token": (AsanaAccessTokenAccessToken,),
            "type": (AsanaAccessTokenType,),
        }

    attribute_map = {
        "access_token": "access_token",
        "type": "type",
    }

    def __init__(
        self_,
        access_token: Union[AsanaAccessTokenAccessToken, str, ActionConnectionAWSSecretsManagerReference],
        type: AsanaAccessTokenType,
        **kwargs,
    ):
        """
        The definition of the ``AsanaAccessToken`` object.

        :param access_token: The ``AsanaAccessToken`` ``access_token``.
        :type access_token: AsanaAccessTokenAccessToken

        :param type: The definition of the ``AsanaAccessToken`` object.
        :type type: AsanaAccessTokenType
        """
        super().__init__(kwargs)

        self_.access_token = access_token
        self_.type = type
