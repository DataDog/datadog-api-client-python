"""
Update a nested folder's parent returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebook_folders_api import NotebookFoldersApi
from datadog_api_client.v2.model.folder_item_parent_request import FolderItemParentRequest
from datadog_api_client.v2.model.folder_nullable_resource_identifier import FolderNullableResourceIdentifier
from datadog_api_client.v2.model.folder_type import FolderType

# the "folder" contains the "destination_folder"
FOLDER_MEMBERSHIP_DATA_RELATIONSHIPS_ITEMS_DATA_0_ID = environ["FOLDER_MEMBERSHIP_DATA_RELATIONSHIPS_ITEMS_DATA_0_ID"]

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
configuration.unstable_operations["add_folder_item_parent"] = True
configuration.unstable_operations["add_folder_items"] = True
configuration.unstable_operations["create_folder"] = True
configuration.unstable_operations["delete_folder"] = True
configuration.unstable_operations["get_folder"] = True
configuration.unstable_operations["list_folder_items"] = True
configuration.unstable_operations["list_folders"] = True
configuration.unstable_operations["remove_folder_item_parent"] = True
configuration.unstable_operations["remove_folder_items"] = True
configuration.unstable_operations["update_folder"] = True
configuration.unstable_operations["update_folder_item_parent"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebookFoldersApi(api_client)
    response = api_instance.update_folder_item_parent(item="folder:12345", body=body)

    print(response)
