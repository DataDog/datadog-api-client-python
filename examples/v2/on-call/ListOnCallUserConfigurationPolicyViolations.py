"""
List configuration policies a user violates returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.on_call_api import OnCallApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["list_on_call_user_configuration_policy_violations"] = True
with ApiClient(configuration) as api_client:
    api_instance = OnCallApi(api_client)
    response = api_instance.list_on_call_user_configuration_policy_violations(
        user_id="00000000-0000-0000-0000-000000000000",
    )

    print(response)
