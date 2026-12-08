"""
Create an Azure execution policy with scope and account target returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.execution_policy_api import ExecutionPolicyApi
from datadog_api_client.v2.model.execution_policy_action_pattern import ExecutionPolicyActionPattern
from datadog_api_client.v2.model.execution_policy_azure_scope import ExecutionPolicyAzureScope
from datadog_api_client.v2.model.execution_policy_azure_scope_rule import ExecutionPolicyAzureScopeRule
from datadog_api_client.v2.model.execution_policy_create_request import ExecutionPolicyCreateRequest
from datadog_api_client.v2.model.execution_policy_create_request_data import ExecutionPolicyCreateRequestData
from datadog_api_client.v2.model.execution_policy_effect import ExecutionPolicyEffect
from datadog_api_client.v2.model.execution_policy_integration import ExecutionPolicyIntegration
from datadog_api_client.v2.model.execution_policy_scope import ExecutionPolicyScope
from datadog_api_client.v2.model.execution_policy_target import ExecutionPolicyTarget
from datadog_api_client.v2.model.execution_policy_type import ExecutionPolicyType
from datadog_api_client.v2.model.execution_policy_write_attributes import ExecutionPolicyWriteAttributes

body = ExecutionPolicyCreateRequest(
    data=ExecutionPolicyCreateRequestData(
        type=ExecutionPolicyType.EXECUTION_POLICY,
        attributes=ExecutionPolicyWriteAttributes(
            name="Cassette Azure Execution Policy exampleexecutionpolicy",
            effect=ExecutionPolicyEffect.DENY,
            action_pattern=ExecutionPolicyActionPattern(
                integration=ExecutionPolicyIntegration.INTEGRATION_AZURE,
                action_fqns=[
                    "com.datadoghq.azure.*",
                ],
            ),
            scope=ExecutionPolicyScope(
                azure=ExecutionPolicyAzureScope(
                    rules=[
                        ExecutionPolicyAzureScopeRule(
                            target_subscriptions=[
                                "11111111-1111-1111-1111-111111111111",
                            ],
                        ),
                    ],
                ),
            ),
            targets=[
                ExecutionPolicyTarget(
                    name="Test Azure account",
                    agent_tags=[
                        "azure_client_id:33333333-3333-3333-3333-333333333333",
                        "azure_tenant_id:22222222-2222-2222-2222-222222222222",
                    ],
                ),
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_execution_policy"] = True
with ApiClient(configuration) as api_client:
    api_instance = ExecutionPolicyApi(api_client)
    response = api_instance.create_execution_policy(body=body)

    print(response)
