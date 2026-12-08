"""
Get a notebook folder returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebook_folders_api import NotebookFoldersApi
from uuid import UUID

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_folder"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebookFoldersApi(api_client)
    response = api_instance.get_folder(
        folder_id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"),
    )

    print(response)
