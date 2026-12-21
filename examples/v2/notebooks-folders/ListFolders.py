"""
List notebook folders returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.notebooks_folders_api import NotebooksFoldersApi

# there is a valid "folder" in the system
FOLDER_DATA_ATTRIBUTES_NAME = environ["FOLDER_DATA_ATTRIBUTES_NAME"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_folder"] = True
configuration.unstable_operations["delete_folder"] = True
configuration.unstable_operations["list_folders"] = True
with ApiClient(configuration) as api_client:
    api_instance = NotebooksFoldersApi(api_client)
    response = api_instance.list_folders(
        filter_q=FOLDER_DATA_ATTRIBUTES_NAME,
        page_number=1,
        page_size=1,
    )

    print(response)
