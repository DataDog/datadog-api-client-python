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
    from datadog_api_client.v2.model.observability_pipeline_database_source_engine_auth_credential import (
        ObservabilityPipelineDatabaseSourceEngineAuthCredential,
    )
    from datadog_api_client.v2.model.observability_pipeline_database_source_engine_auth_strategy import (
        ObservabilityPipelineDatabaseSourceEngineAuthStrategy,
    )
    from datadog_api_client.v2.model.observability_pipeline_azure_data_explorer_destination_auth_azure_cli import (
        ObservabilityPipelineAzureDataExplorerDestinationAuthAzureCli,
    )
    from datadog_api_client.v2.model.observability_pipeline_azure_data_explorer_destination_auth_client_secret import (
        ObservabilityPipelineAzureDataExplorerDestinationAuthClientSecret,
    )
    from datadog_api_client.v2.model.observability_pipeline_azure_data_explorer_destination_auth_client_certificate import (
        ObservabilityPipelineAzureDataExplorerDestinationAuthClientCertificate,
    )
    from datadog_api_client.v2.model.observability_pipeline_azure_data_explorer_destination_auth_managed_identity import (
        ObservabilityPipelineAzureDataExplorerDestinationAuthManagedIdentity,
    )
    from datadog_api_client.v2.model.observability_pipeline_azure_data_explorer_managed_identity_client_assertion import (
        ObservabilityPipelineAzureDataExplorerManagedIdentityClientAssertion,
    )
    from datadog_api_client.v2.model.observability_pipeline_azure_data_explorer_destination_auth_workload_identity import (
        ObservabilityPipelineAzureDataExplorerDestinationAuthWorkloadIdentity,
    )


class ObservabilityPipelineDatabaseSourceEngineAuth(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_database_source_engine_auth_credential import (
            ObservabilityPipelineDatabaseSourceEngineAuthCredential,
        )
        from datadog_api_client.v2.model.observability_pipeline_database_source_engine_auth_strategy import (
            ObservabilityPipelineDatabaseSourceEngineAuthStrategy,
        )

        return {
            "credential": (ObservabilityPipelineDatabaseSourceEngineAuthCredential,),
            "strategy": (ObservabilityPipelineDatabaseSourceEngineAuthStrategy,),
        }

    attribute_map = {
        "credential": "credential",
        "strategy": "strategy",
    }

    def __init__(
        self_,
        strategy: ObservabilityPipelineDatabaseSourceEngineAuthStrategy,
        credential: Union[
            ObservabilityPipelineDatabaseSourceEngineAuthCredential,
            ObservabilityPipelineAzureDataExplorerDestinationAuthAzureCli,
            ObservabilityPipelineAzureDataExplorerDestinationAuthClientSecret,
            ObservabilityPipelineAzureDataExplorerDestinationAuthClientCertificate,
            ObservabilityPipelineAzureDataExplorerDestinationAuthManagedIdentity,
            ObservabilityPipelineAzureDataExplorerManagedIdentityClientAssertion,
            ObservabilityPipelineAzureDataExplorerDestinationAuthWorkloadIdentity,
            UnsetType,
        ] = unset,
        **kwargs,
    ):
        """
        How the source authenticates to Microsoft SQL Server. Required when ``type`` is ``mssql`` , and not allowed for other engines.

        :param credential: Azure credential used to get Microsoft Entra ID tokens. Required when ``strategy`` is ``entra_id`` , and not allowed when ``strategy`` is ``sql``. The ``azure_credential_kind`` field selects the credential type.
        :type credential: ObservabilityPipelineDatabaseSourceEngineAuthCredential, optional

        :param strategy: The authentication strategy.

            * ``sql`` : SQL Server authentication, with ``User ID`` and ``Password`` in the connection string.
            * ``entra_id`` : Microsoft Entra ID authentication with ``credential``. The connection string must not contain ``User ID`` or ``Password``.
        :type strategy: ObservabilityPipelineDatabaseSourceEngineAuthStrategy
        """
        if credential is not unset:
            kwargs["credential"] = credential
        super().__init__(kwargs)

        self_.strategy = strategy
