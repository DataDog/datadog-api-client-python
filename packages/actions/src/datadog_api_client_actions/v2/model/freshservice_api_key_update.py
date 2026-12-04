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
    from datadog_api_client_actions.v2.model.freshservice_api_key_update_api_key import FreshserviceAPIKeyUpdateApiKey
    from datadog_api_client_actions.v2.model.freshservice_api_key_update_domain import FreshserviceAPIKeyUpdateDomain
    from datadog_api_client_actions.v2.model.freshservice_api_key_type import FreshserviceAPIKeyType
    from datadog_api_client_actions.v2.model.action_connection_aws_secrets_manager_reference import (
        ActionConnectionAWSSecretsManagerReference,
    )


class FreshserviceAPIKeyUpdate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.freshservice_api_key_update_api_key import (
            FreshserviceAPIKeyUpdateApiKey,
        )
        from datadog_api_client_actions.v2.model.freshservice_api_key_update_domain import (
            FreshserviceAPIKeyUpdateDomain,
        )
        from datadog_api_client_actions.v2.model.freshservice_api_key_type import FreshserviceAPIKeyType

        return {
            "api_key": (FreshserviceAPIKeyUpdateApiKey,),
            "domain": (FreshserviceAPIKeyUpdateDomain,),
            "type": (FreshserviceAPIKeyType,),
        }

    attribute_map = {
        "api_key": "api_key",
        "domain": "domain",
        "type": "type",
    }

    def __init__(
        self_,
        type: FreshserviceAPIKeyType,
        api_key: Union[
            FreshserviceAPIKeyUpdateApiKey, str, ActionConnectionAWSSecretsManagerReference, UnsetType
        ] = unset,
        domain: Union[
            FreshserviceAPIKeyUpdateDomain, str, ActionConnectionAWSSecretsManagerReference, UnsetType
        ] = unset,
        **kwargs,
    ):
        """
        The definition of the ``FreshserviceAPIKey`` object.

        :param api_key: The ``FreshserviceAPIKeyUpdate`` ``api_key``.
        :type api_key: FreshserviceAPIKeyUpdateApiKey, optional

        :param domain: The ``FreshserviceAPIKeyUpdate`` ``domain``.
        :type domain: FreshserviceAPIKeyUpdateDomain, optional

        :param type: The definition of the ``FreshserviceAPIKey`` object.
        :type type: FreshserviceAPIKeyType
        """
        if api_key is not unset:
            kwargs["api_key"] = api_key
        if domain is not unset:
            kwargs["domain"] = domain
        super().__init__(kwargs)

        self_.type = type
