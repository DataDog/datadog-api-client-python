"""
Move an item into a notebook folder returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebook_folders_api import NotebookFoldersApi
from datadog_api_client.v2.model.folder_item_parent_add_request import FolderItemParentAddRequest
from datadog_api_client.v2.model.folder_resource_identifier import FolderResourceIdentifier
from datadog_api_client.v2.model.folder_type import FolderType
from uuid import UUID

body = FolderItemParentAddRequest(
    data=FolderResourceIdentifier(
        id=UUID("44444444-4444-4444-8444-444444444444"),
        type=FolderType.FOLDERS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["add_folder_item_parent"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebookFoldersApi(api_client)
    response = api_instance.add_folder_item_parent(item="notebook:1234", body=body)

    print(response)
