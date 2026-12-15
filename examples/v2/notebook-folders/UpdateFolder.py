"""
Update a notebook folder returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebook_folders_api import NotebookFoldersApi
from datadog_api_client.v2.model.folder_type import FolderType
from datadog_api_client.v2.model.folder_update_attributes import FolderUpdateAttributes
from datadog_api_client.v2.model.folder_update_data import FolderUpdateData
from datadog_api_client.v2.model.folder_update_request import FolderUpdateRequest

# there is a valid "folder" in the system
FOLDER_DATA_ID = environ["FOLDER_DATA_ID"]

body = FolderUpdateRequest(
    data=FolderUpdateData(
        type=FolderType.FOLDERS,
        id=FOLDER_DATA_ID,
        attributes=FolderUpdateAttributes(
            name="Example-Notebook-Folder",
            description="Updated by the API BDD suite",
        ),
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
    response = api_instance.update_folder(folder_id=FOLDER_DATA_ID, body=body)

    print(response)
