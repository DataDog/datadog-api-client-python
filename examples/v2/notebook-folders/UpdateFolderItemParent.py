"""
Update an item's parent folder returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebook_folders_api import NotebookFoldersApi
from datadog_api_client.v2.model.folder_item_parent_request import FolderItemParentRequest
from datadog_api_client.v2.model.folder_nullable_resource_identifier import FolderNullableResourceIdentifier
from datadog_api_client.v2.model.folder_type import FolderType
from uuid import UUID

body = FolderItemParentRequest(
    data=FolderNullableResourceIdentifier(
        id=UUID("44444444-4444-4444-8444-444444444444"),
        type=FolderType.FOLDERS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_folder_item_parent"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebookFoldersApi(api_client)
    response = api_instance.update_folder_item_parent(item="notebook:1234", body=body)

    print(response)
