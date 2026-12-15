"""
Remove initial contents from a notebook folder returns empty linkage
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebook_folders_api import NotebookFoldersApi
from datadog_api_client.v2.model.folder_items_request import FolderItemsRequest
from datadog_api_client.v2.model.folder_resource_identifier import FolderResourceIdentifier
from datadog_api_client.v2.model.folder_type import FolderType

# there is a valid "folder_with_initial_contents" in the system
FOLDER_WITH_INITIAL_CONTENTS_DATA_ID = environ["FOLDER_WITH_INITIAL_CONTENTS_DATA_ID"]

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
    response = api_instance.remove_folder_items(folder_id=FOLDER_WITH_INITIAL_CONTENTS_DATA_ID, body=body)

    print(response)
