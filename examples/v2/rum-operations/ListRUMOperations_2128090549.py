"""
Search RUM operations returns "OK" response with pagination
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.rum_operations_api import RUMOperationsApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = RUMOperationsApi(api_client)
    items = api_instance.list_rum_operations_with_pagination(
        query="examplerumoperation",
        page_limit=1,
    )
    for item in items:
        print(item)
