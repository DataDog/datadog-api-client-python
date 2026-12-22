"""
List team remappings returns "OK" response with pagination
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.teams_api import TeamsApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["list_team_remappings"] = True
with ApiClient(configuration) as api_client:
    api_instance = TeamsApi(api_client)
    items = api_instance.list_team_remappings_with_pagination()
    for item in items:
        print(item)
