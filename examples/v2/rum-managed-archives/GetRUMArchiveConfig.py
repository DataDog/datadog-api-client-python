"""
Get an archive configuration returns "OK" response
"""

from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.rum_managed_archives_api import RUMManagedArchivesApi
from uuid import UUID

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = RUMManagedArchivesApi(api_client)
    response = api_instance.get_rum_archive_config(
        app_id=UUID("15941ba1-e256-4701-9443-96c824b13e88"),
    )

    print(response)
