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
    from datadog_api_client_actions.v2.model.virus_total_api_key_api_key import VirusTotalAPIKeyApiKey
    from datadog_api_client_actions.v2.model.virus_total_api_key_type import VirusTotalAPIKeyType
    from datadog_api_client_actions.v2.model.action_connection_aws_secrets_manager_reference import (
        ActionConnectionAWSSecretsManagerReference,
    )


class VirusTotalAPIKey(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.virus_total_api_key_api_key import VirusTotalAPIKeyApiKey
        from datadog_api_client_actions.v2.model.virus_total_api_key_type import VirusTotalAPIKeyType

        return {
            "api_key": (VirusTotalAPIKeyApiKey,),
            "type": (VirusTotalAPIKeyType,),
        }

    attribute_map = {
        "api_key": "api_key",
        "type": "type",
    }

    def __init__(
        self_,
        api_key: Union[VirusTotalAPIKeyApiKey, str, ActionConnectionAWSSecretsManagerReference],
        type: VirusTotalAPIKeyType,
        **kwargs,
    ):
        """
        The definition of the ``VirusTotalAPIKey`` object.

        :param api_key: The ``VirusTotalAPIKey`` ``api_key``.
        :type api_key: VirusTotalAPIKeyApiKey

        :param type: The definition of the ``VirusTotalAPIKey`` object.
        :type type: VirusTotalAPIKeyType
        """
        super().__init__(kwargs)

        self_.api_key = api_key
        self_.type = type
