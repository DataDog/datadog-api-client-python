"""
Create an OpenAI Audit Logs integration account returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.open_ai_audit_logs_integration_api import OpenAIAuditLogsIntegrationApi
from datadog_api_client.v2.model.integration_account_type import IntegrationAccountType
from datadog_api_client.v2.model.open_ai_audit_logs_audit_logs_integration_dataflow_request import (
    OpenAIAuditLogsAuditLogsIntegrationDataflowRequest,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_account_bearer_token_auth_request import (
    OpenAIAuditLogsIntegrationAccountBearerTokenAuthRequest,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_account_bearer_token_auth_type import (
    OpenAIAuditLogsIntegrationAccountBearerTokenAuthType,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_account_create_attributes import (
    OpenAIAuditLogsIntegrationAccountCreateAttributes,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_account_create_data import (
    OpenAIAuditLogsIntegrationAccountCreateData,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_account_create_request import (
    OpenAIAuditLogsIntegrationAccountCreateRequest,
)
from datadog_api_client.v2.model.open_ai_audit_logs_integration_dataflows_request import (
    OpenAIAuditLogsIntegrationDataflowsRequest,
)

body = OpenAIAuditLogsIntegrationAccountCreateRequest(
    data=OpenAIAuditLogsIntegrationAccountCreateData(
        attributes=OpenAIAuditLogsIntegrationAccountCreateAttributes(
            name="openai-audit-logs-acme",
            authentication=OpenAIAuditLogsIntegrationAccountBearerTokenAuthRequest(
                auth_type=OpenAIAuditLogsIntegrationAccountBearerTokenAuthType.BEARER_TOKEN,
                token="your-token",
            ),
            dataflows=OpenAIAuditLogsIntegrationDataflowsRequest(
                openai_audit_logs=OpenAIAuditLogsAuditLogsIntegrationDataflowRequest(
                    enabled=True,
                ),
            ),
        ),
        type=IntegrationAccountType.INTEGRATION_ACCOUNT,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_open_ai_audit_logs_integration_account"] = True
with ApiClient(configuration) as api_client:
    api_instance = OpenAIAuditLogsIntegrationApi(api_client)
    response = api_instance.create_open_ai_audit_logs_integration_account(body=body)

    print(response)
