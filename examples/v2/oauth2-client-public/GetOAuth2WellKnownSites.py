"""
Get OAuth2 well-known sites returns "OK" response
"""

from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.o_auth2_client_public_api import OAuth2ClientPublicApi

configuration = Configuration()
configuration.unstable_operations["get_o_auth2_well_known_sites"] = True
with ApiClient(configuration) as api_client:
    api_instance = OAuth2ClientPublicApi(api_client)
    response = api_instance.get_o_auth2_well_known_sites()

    print(response)
