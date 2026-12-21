"""
Update a notebook folder returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebooks_folders_api import NotebooksFoldersApi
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
            name="nbk-876-bdd-updated-Example-Notebooks-Folder",
            description="Updated by the API BDD suite",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_folder"] = True
configuration.unstable_operations["delete_folder"] = True
configuration.unstable_operations["update_folder"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebooksFoldersApi(api_client)
    response = api_instance.update_folder(folder_id=FOLDER_DATA_ID, body=body)

    print(response)
