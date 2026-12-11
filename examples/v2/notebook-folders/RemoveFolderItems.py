"""
Remove items from a notebook folder returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebook_folders_api import NotebookFoldersApi
from datadog_api_client.v2.model.folder_items_request import FolderItemsRequest
from datadog_api_client.v2.model.folder_notebook_resource_identifier import FolderNotebookResourceIdentifier
from datadog_api_client.v2.model.folder_notebook_type import FolderNotebookType
from uuid import UUID

body = FolderItemsRequest(
    data=[
        FolderNotebookResourceIdentifier(
            id="12345",
            type=FolderNotebookType.NOTEBOOKS,
        ),
    ],
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["remove_folder_items"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebookFoldersApi(api_client)
    response = api_instance.remove_folder_items(folder_id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body)

    print(response)
