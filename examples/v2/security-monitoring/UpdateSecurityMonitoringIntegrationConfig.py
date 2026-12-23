"""
Update an entity context sync configuration returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi
from datadog_api_client.v2.model.security_monitoring_google_workspace_integration_config_update_attributes import (
    SecurityMonitoringGoogleWorkspaceIntegrationConfigUpdateAttributes,
)
from datadog_api_client.v2.model.security_monitoring_integration_config_google_workspace_secrets import (
    SecurityMonitoringIntegrationConfigGoogleWorkspaceSecrets,
)
from datadog_api_client.v2.model.security_monitoring_integration_config_google_workspace_service_account import (
    SecurityMonitoringIntegrationConfigGoogleWorkspaceServiceAccount,
)
from datadog_api_client.v2.model.security_monitoring_integration_config_resource_type import (
    SecurityMonitoringIntegrationConfigResourceType,
)
from datadog_api_client.v2.model.security_monitoring_integration_config_settings import (
    SecurityMonitoringIntegrationConfigSettings,
)
from datadog_api_client.v2.model.security_monitoring_integration_config_update_data import (
    SecurityMonitoringIntegrationConfigUpdateData,
)
from datadog_api_client.v2.model.security_monitoring_integration_config_update_request import (
    SecurityMonitoringIntegrationConfigUpdateRequest,
)
from datadog_api_client.v2.model.security_monitoring_integration_type_google_workspace import (
    SecurityMonitoringIntegrationTypeGoogleWorkspace,
)

body = SecurityMonitoringIntegrationConfigUpdateRequest(
    data=SecurityMonitoringIntegrationConfigUpdateData(
        type=SecurityMonitoringIntegrationConfigResourceType.INTEGRATION_CONFIG,
        attributes=SecurityMonitoringGoogleWorkspaceIntegrationConfigUpdateAttributes(
            integration_type=SecurityMonitoringIntegrationTypeGoogleWorkspace.GOOGLE_WORKSPACE,
            domain="siem-test.com",
            enabled=True,
            name="My GWS Integration (renamed)",
            secrets=SecurityMonitoringIntegrationConfigGoogleWorkspaceSecrets(
                service_account_json=SecurityMonitoringIntegrationConfigGoogleWorkspaceServiceAccount(
                    type="service_account",
                    project_id="my-project",
                    private_key="-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----",
                    client_email="svc@my-project.iam.gserviceaccount.com",
                ),
                admin_email="admin@example.com",
            ),
            settings=SecurityMonitoringIntegrationConfigSettings([("setting1", "value1")]),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_security_monitoring_integration_config"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.update_security_monitoring_integration_config(
        integration_config_id="integration_config_id", body=body
    )

    print(response)
