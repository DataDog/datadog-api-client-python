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
    from datadog_api_client_actions.v2.model.gcp_service_account_private_key import GCPServiceAccountPrivateKey
    from datadog_api_client_actions.v2.model.gcp_service_account_service_account_email import (
        GCPServiceAccountServiceAccountEmail,
    )
    from datadog_api_client_actions.v2.model.gcp_service_account_credential_type import GCPServiceAccountCredentialType
    from datadog_api_client_actions.v2.model.action_connection_aws_secrets_manager_reference import (
        ActionConnectionAWSSecretsManagerReference,
    )


class GCPServiceAccount(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.gcp_service_account_private_key import GCPServiceAccountPrivateKey
        from datadog_api_client_actions.v2.model.gcp_service_account_service_account_email import (
            GCPServiceAccountServiceAccountEmail,
        )
        from datadog_api_client_actions.v2.model.gcp_service_account_credential_type import (
            GCPServiceAccountCredentialType,
        )

        return {
            "private_key": (GCPServiceAccountPrivateKey,),
            "service_account_email": (GCPServiceAccountServiceAccountEmail,),
            "type": (GCPServiceAccountCredentialType,),
        }

    attribute_map = {
        "private_key": "private_key",
        "service_account_email": "service_account_email",
        "type": "type",
    }

    def __init__(
        self_,
        private_key: Union[GCPServiceAccountPrivateKey, str, ActionConnectionAWSSecretsManagerReference],
        service_account_email: Union[
            GCPServiceAccountServiceAccountEmail, str, ActionConnectionAWSSecretsManagerReference
        ],
        type: GCPServiceAccountCredentialType,
        **kwargs,
    ):
        """
        The definition of the ``GCPServiceAccount`` object.

        :param private_key: The ``GCPServiceAccount`` ``private_key``.
        :type private_key: GCPServiceAccountPrivateKey

        :param service_account_email: The ``GCPServiceAccount`` ``service_account_email``.
        :type service_account_email: GCPServiceAccountServiceAccountEmail

        :param type: The definition of the ``GCPServiceAccount`` object.
        :type type: GCPServiceAccountCredentialType
        """
        super().__init__(kwargs)

        self_.private_key = private_key
        self_.service_account_email = service_account_email
        self_.type = type
