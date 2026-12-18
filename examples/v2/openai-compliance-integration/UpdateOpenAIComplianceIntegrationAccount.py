"""
Update an OpenAI Compliance integration account returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.open_ai_compliance_integration_api import OpenAIComplianceIntegrationApi
from datadog_api_client.v2.model.integration_account_type import IntegrationAccountType
from datadog_api_client.v2.model.open_ai_compliance_agent_console_integration_dataflow_request import (
    OpenAIComplianceAgentConsoleIntegrationDataflowRequest,
)
from datadog_api_client.v2.model.open_ai_compliance_app_auth_logs_integration_dataflow_request import (
    OpenAIComplianceAppAuthLogsIntegrationDataflowRequest,
)
from datadog_api_client.v2.model.open_ai_compliance_app_logs_integration_dataflow_request import (
    OpenAIComplianceAppLogsIntegrationDataflowRequest,
)
from datadog_api_client.v2.model.open_ai_compliance_audit_logs_integration_dataflow_request import (
    OpenAIComplianceAuditLogsIntegrationDataflowRequest,
)
from datadog_api_client.v2.model.open_ai_compliance_auth_logs_integration_dataflow_request import (
    OpenAIComplianceAuthLogsIntegrationDataflowRequest,
)
from datadog_api_client.v2.model.open_ai_compliance_codex_logs_integration_dataflow_request import (
    OpenAIComplianceCodexLogsIntegrationDataflowRequest,
)
from datadog_api_client.v2.model.open_ai_compliance_codex_security_logs_integration_dataflow_request import (
    OpenAIComplianceCodexSecurityLogsIntegrationDataflowRequest,
)
from datadog_api_client.v2.model.open_ai_compliance_conversation_messages_integration_dataflow_request import (
    OpenAIComplianceConversationMessagesIntegrationDataflowRequest,
)
from datadog_api_client.v2.model.open_ai_compliance_integration_account_bearer_token_auth_type import (
    OpenAIComplianceIntegrationAccountBearerTokenAuthType,
)
from datadog_api_client.v2.model.open_ai_compliance_integration_account_bearer_token_auth_update import (
    OpenAIComplianceIntegrationAccountBearerTokenAuthUpdate,
)
from datadog_api_client.v2.model.open_ai_compliance_integration_account_settings_update import (
    OpenAIComplianceIntegrationAccountSettingsUpdate,
)
from datadog_api_client.v2.model.open_ai_compliance_integration_account_update_attributes import (
    OpenAIComplianceIntegrationAccountUpdateAttributes,
)
from datadog_api_client.v2.model.open_ai_compliance_integration_account_update_data import (
    OpenAIComplianceIntegrationAccountUpdateData,
)
from datadog_api_client.v2.model.open_ai_compliance_integration_account_update_request import (
    OpenAIComplianceIntegrationAccountUpdateRequest,
)
from datadog_api_client.v2.model.open_ai_compliance_integration_dataflows_request import (
    OpenAIComplianceIntegrationDataflowsRequest,
)

body = OpenAIComplianceIntegrationAccountUpdateRequest(
    data=OpenAIComplianceIntegrationAccountUpdateData(
        attributes=OpenAIComplianceIntegrationAccountUpdateAttributes(
            name="openai-compliance-acme",
            authentication=OpenAIComplianceIntegrationAccountBearerTokenAuthUpdate(
                auth_type=OpenAIComplianceIntegrationAccountBearerTokenAuthType.BEARER_TOKEN,
                token="your-token",
            ),
            settings=OpenAIComplianceIntegrationAccountSettingsUpdate(
                openai_compliance_workspace_id="11111111-aaaa-bbbb-cccc-dddddddddddd",
            ),
            dataflows=OpenAIComplianceIntegrationDataflowsRequest(
                openai_compliance_audit_logs=OpenAIComplianceAuditLogsIntegrationDataflowRequest(
                    enabled=True,
                ),
                openai_compliance_auth_logs=OpenAIComplianceAuthLogsIntegrationDataflowRequest(
                    enabled=True,
                ),
                openai_compliance_app_auth_logs=OpenAIComplianceAppAuthLogsIntegrationDataflowRequest(
                    enabled=True,
                ),
                openai_compliance_codex_security_logs=OpenAIComplianceCodexSecurityLogsIntegrationDataflowRequest(
                    enabled=True,
                ),
                openai_compliance_app_logs=OpenAIComplianceAppLogsIntegrationDataflowRequest(
                    enabled=True,
                ),
                openai_compliance_codex_logs=OpenAIComplianceCodexLogsIntegrationDataflowRequest(
                    enabled=True,
                ),
                openai_compliance_conversation_messages=OpenAIComplianceConversationMessagesIntegrationDataflowRequest(
                    enabled=True,
                ),
                openai_compliance_agent_console=OpenAIComplianceAgentConsoleIntegrationDataflowRequest(
                    enabled=True,
                ),
            ),
        ),
        id="6d4a9e13-2b7c-4f85-a1e9-3c0b8d5f7a26",
        type=IntegrationAccountType.INTEGRATION_ACCOUNT,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_open_ai_compliance_integration_account"] = True
with ApiClient(configuration) as api_client:
    api_instance = OpenAIComplianceIntegrationApi(api_client)
    response = api_instance.update_open_ai_compliance_integration_account(account_id="account_id", body=body)

    print(response)
