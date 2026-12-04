"""
Get an IaC custom rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.code_security_api import CodeSecurityApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_security_ia_c_custom_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = CodeSecurityApi(api_client)
    response = api_instance.get_security_ia_c_custom_rule(
        rule_id="rule_id",
    )

    print(response)
