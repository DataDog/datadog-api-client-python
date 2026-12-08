"""
Create a notebook folder returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebook_folders_api import NotebookFoldersApi
from datadog_api_client.v2.model.folder_create_attributes import FolderCreateAttributes
from datadog_api_client.v2.model.folder_create_data import FolderCreateData
from datadog_api_client.v2.model.folder_create_relationships import FolderCreateRelationships
from datadog_api_client.v2.model.folder_create_request import FolderCreateRequest
from datadog_api_client.v2.model.folder_items_request import FolderItemsRequest
from datadog_api_client.v2.model.folder_notebook_resource_identifier import FolderNotebookResourceIdentifier
from datadog_api_client.v2.model.folder_notebook_type import FolderNotebookType
from datadog_api_client.v2.model.folder_type import FolderType

body = FolderCreateRequest(
    data=FolderCreateData(
        attributes=FolderCreateAttributes(
            description=None,
            name="L",
        ),
        relationships=FolderCreateRelationships(
            items=FolderItemsRequest(
                data=[
                    FolderNotebookResourceIdentifier(
                        id="12345",
                        type=FolderNotebookType.NOTEBOOKS,
                    ),
                ],
            ),
        ),
        type=FolderType.FOLDERS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_folder"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebookFoldersApi(api_client)
    response = api_instance.create_folder(body=body)

    print(response)
