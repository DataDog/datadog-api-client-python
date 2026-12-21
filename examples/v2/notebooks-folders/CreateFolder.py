"""
Create a notebook folder returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebooks_folders_api import NotebooksFoldersApi
from datadog_api_client.v2.model.folder_create_attributes import FolderCreateAttributes
from datadog_api_client.v2.model.folder_create_data import FolderCreateData
from datadog_api_client.v2.model.folder_create_request import FolderCreateRequest
from datadog_api_client.v2.model.folder_type import FolderType

body = FolderCreateRequest(
    data=FolderCreateData(
        type=FolderType.FOLDERS,
        attributes=FolderCreateAttributes(
            name="nbk-876-bdd-create-Example-Notebooks-Folder",
            description="Created by the API BDD suite",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_folder"] = True
configuration.unstable_operations["delete_folder"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebooksFoldersApi(api_client)
    response = api_instance.create_folder(body=body)

    print(response)
