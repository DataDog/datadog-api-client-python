"""
Confirm deletion of an AI Gateway routing rule returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.ai_gateway_api import AIGatewayApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["confirm_ai_gateway_routing_rule_deletion"] = True
with ApiClient(configuration) as api_client:
    api_instance = AIGatewayApi(api_client)
    api_instance.confirm_ai_gateway_routing_rule_deletion(
        slug="slug",
        version="version",
    )
