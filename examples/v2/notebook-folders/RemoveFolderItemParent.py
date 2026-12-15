"""
Detach an item from its parent folder returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebook_folders_api import NotebookFoldersApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["remove_folder_item_parent"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebookFoldersApi(api_client)
    response = api_instance.remove_folder_item_parent(
        item="notebook:1234",
    )

    print(response)
