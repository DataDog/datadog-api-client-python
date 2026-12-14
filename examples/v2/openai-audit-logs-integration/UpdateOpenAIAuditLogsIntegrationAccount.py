"""
Update an OpenAI Audit Logs integration account returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.open_ai_audit_logs_integration_api import OpenAIAuditLogsIntegrationApi
from datadog_api_client.v2.model.integration_account_type import IntegrationAccountType
from datadog_api_client.v2.model.open_ai_audit_logs_audit_logs_integration_dataflow_request import (
    OpenAIAuditLogsAuditLogsIntegrationDataflowRequest,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_account_bearer_token_auth_type import (
    OpenAIAuditLogsIntegrationAccountBearerTokenAuthType,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_account_bearer_token_auth_update import (
    OpenAIAuditLogsIntegrationAccountBearerTokenAuthUpdate,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_account_update_attributes import (
    OpenAIAuditLogsIntegrationAccountUpdateAttributes,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_account_update_data import (
    OpenAIAuditLogsIntegrationAccountUpdateData,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_account_update_request import (
    OpenAIAuditLogsIntegrationAccountUpdateRequest,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_dataflows_request import (
    OpenAIAuditLogsIntegrationDataflowsRequest,
)

body = OpenAIAuditLogsIntegrationAccountUpdateRequest(
    data=OpenAIAuditLogsIntegrationAccountUpdateData(
        attributes=OpenAIAuditLogsIntegrationAccountUpdateAttributes(
            name="openai-audit-logs-acme",
            authentication=OpenAIAuditLogsIntegrationAccountBearerTokenAuthUpdate(
                auth_type=OpenAIAuditLogsIntegrationAccountBearerTokenAuthType.BEARER_TOKEN,
                token="your-token",
            ),
            dataflows=OpenAIAuditLogsIntegrationDataflowsRequest(
                openai_audit_logs=OpenAIAuditLogsAuditLogsIntegrationDataflowRequest(
                    enabled=True,
                ),
            ),
        ),
        id="4c7e9a21-6f3d-4b8e-a5c2-9d1e7f0b3a64",
        type=IntegrationAccountType.INTEGRATION_ACCOUNT,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_open_ai_audit_logs_integration_account"] = True
with ApiClient(configuration) as api_client:
    api_instance = OpenAIAuditLogsIntegrationApi(api_client)
    response = api_instance.update_open_ai_audit_logs_integration_account(account_id="account_id", body=body)

    print(response)
