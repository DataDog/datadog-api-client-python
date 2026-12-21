"""
Remove items from a notebook folder returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebooks_folders_api import NotebooksFoldersApi
from datadog_api_client.v2.model.folder_items_request import FolderItemsRequest
from datadog_api_client.v2.model.folder_resource_identifier import FolderResourceIdentifier
from datadog_api_client.v2.model.folder_type import FolderType

# there is a valid "folder" in the system
FOLDER_DATA_ID = environ["FOLDER_DATA_ID"]

# there is a valid "destination_folder" in the system
DESTINATION_FOLDER_DATA_ID = environ["DESTINATION_FOLDER_DATA_ID"]

body = FolderItemsRequest(
    data=[
        FolderResourceIdentifier(
            type=FolderType.FOLDERS,
            id=DESTINATION_FOLDER_DATA_ID,
        ),
    ],
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["add_folder_items"] = True
configuration.unstable_operations["create_folder"] = True
configuration.unstable_operations["delete_folder"] = True
configuration.unstable_operations["remove_folder_items"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebooksFoldersApi(api_client)
    response = api_instance.remove_folder_items(folder_id=FOLDER_DATA_ID, body=body)

    print(response)
