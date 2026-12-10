"""
Create or update an archive configuration returns "OK" response
"""

from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.rum_managed_archives_api import RUMManagedArchivesApi
from datadog_api_client.v2.model.rum_archive_config_type import RumArchiveConfigType
from datadog_api_client.v2.model.rum_archive_config_upsert_attributes import RumArchiveConfigUpsertAttributes
from datadog_api_client.v2.model.rum_archive_config_upsert_data import RumArchiveConfigUpsertData
from datadog_api_client.v2.model.rum_archive_config_upsert_request import RumArchiveConfigUpsertRequest
from uuid import UUID

body = RumArchiveConfigUpsertRequest(
    data=RumArchiveConfigUpsertData(
        attributes=RumArchiveConfigUpsertAttributes(
            enabled=True,
            retention_days=90,
        ),
        id=UUID("abcd1234-0000-0000-abcd-1234abcd5678"),
        type=RumArchiveConfigType.RUM_ARCHIVE_CONFIG,
    ),
)

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = RUMManagedArchivesApi(api_client)
    response = api_instance.update_rum_archive_config(app_id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body)

    print(response)
