"""
Update an item's parent folder returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebooks_folders_api import NotebooksFoldersApi
from datadog_api_client.v2.model.folder_item_parent_request import FolderItemParentRequest
from datadog_api_client.v2.model.folder_nullable_resource_identifier import FolderNullableResourceIdentifier
from datadog_api_client.v2.model.folder_type import FolderType

# there is a valid "destination_folder" in the system
DESTINATION_FOLDER_DATA_ID = environ["DESTINATION_FOLDER_DATA_ID"]

# there is a valid "target_folder" in the system
TARGET_FOLDER_DATA_ID = environ["TARGET_FOLDER_DATA_ID"]

body = FolderItemParentRequest(
    data=FolderNullableResourceIdentifier(
        type=FolderType.FOLDERS,
        id=TARGET_FOLDER_DATA_ID,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["add_folder_items"] = True
configuration.unstable_operations["create_folder"] = True
configuration.unstable_operations["delete_folder"] = True
configuration.unstable_operations["update_folder_item_parent"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebooksFoldersApi(api_client)
    response = api_instance.update_folder_item_parent(item="folder:", body=body)

    print(response)
