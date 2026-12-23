"""
List deployment gate feedback returns "OK" response with pagination
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.deployment_gates_api import DeploymentGatesApi
from uuid import UUID

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["list_deployment_gate_feedback"] = True
with ApiClient(configuration) as api_client:
    api_instance = DeploymentGatesApi(api_client)
    items = api_instance.list_deployment_gate_feedback_with_pagination(
        id=UUID("1b8b7a52-5f2e-4b55-9d2a-6c7f9e8a1d01"),
    )
    for item in items:
        print(item)
