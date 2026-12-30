"""
List violations of an On-Call configuration policy returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.on_call_api import OnCallApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["list_on_call_configuration_policy_violations"] = True
with ApiClient(configuration) as api_client:
    api_instance = OnCallApi(api_client)
    response = api_instance.list_on_call_configuration_policy_violations(
        policy_id="3f2c9c3e-5f5b-4c8f-9a5e-2f0e7b0d1a11",
    )

    print(response)
