"""
Get an action bundle manifest
"""

from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.action_platform_api import ActionPlatformApi

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = ActionPlatformApi(api_client)
    response = api_instance.get_action_platform_bundle(
        bundle_name="com.datadoghq.http",
        client="WORKFLOWS",
    )

    print(response)
