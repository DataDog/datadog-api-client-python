"""
Get an OpenAI Audit Logs integration account returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.open_ai_audit_logs_integration_api import OpenAIAuditLogsIntegrationApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_open_ai_audit_logs_integration_account"] = True
with ApiClient(configuration) as api_client:
    api_instance = OpenAIAuditLogsIntegrationApi(api_client)
    response = api_instance.get_open_ai_audit_logs_integration_account(
        account_id="account_id",
    )

    print(response)
