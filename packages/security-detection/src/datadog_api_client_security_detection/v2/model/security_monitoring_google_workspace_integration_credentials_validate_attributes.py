# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.security_monitoring_integration_type_google_workspace import (
        SecurityMonitoringIntegrationTypeGoogleWorkspace,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_integration_config_google_workspace_secrets import (
        SecurityMonitoringIntegrationConfigGoogleWorkspaceSecrets,
    )


class SecurityMonitoringGoogleWorkspaceIntegrationCredentialsValidateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_integration_type_google_workspace import (
            SecurityMonitoringIntegrationTypeGoogleWorkspace,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_integration_config_google_workspace_secrets import (
            SecurityMonitoringIntegrationConfigGoogleWorkspaceSecrets,
        )

        return {
            "domain": (str,),
            "integration_type": (SecurityMonitoringIntegrationTypeGoogleWorkspace,),
            "secrets": (SecurityMonitoringIntegrationConfigGoogleWorkspaceSecrets,),
        }

    attribute_map = {
        "domain": "domain",
        "integration_type": "integration_type",
        "secrets": "secrets",
    }

    def __init__(
        self_,
        domain: str,
        integration_type: SecurityMonitoringIntegrationTypeGoogleWorkspace,
        secrets: SecurityMonitoringIntegrationConfigGoogleWorkspaceSecrets,
        **kwargs,
    ):
        """
        The Google Workspace credentials to validate against the external entity source.

        :param domain: The domain associated with the external entity source.
        :type domain: str

        :param integration_type: The source type for a Google Workspace entity context sync.
        :type integration_type: SecurityMonitoringIntegrationTypeGoogleWorkspace

        :param secrets: Credentials for a Google Workspace entity context sync.
        :type secrets: SecurityMonitoringIntegrationConfigGoogleWorkspaceSecrets
        """
        super().__init__(kwargs)

        self_.domain = domain
        self_.integration_type = integration_type
        self_.secrets = secrets
