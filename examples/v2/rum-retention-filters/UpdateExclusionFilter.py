"""
Update a RUM exclusion filter returns "Updated" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.rum_retention_filters_api import RUMRetentionFiltersApi
from datadog_api_client.v2.model.rum_exclusion_filter_type import RUMExclusionFilterType
from datadog_api_client.v2.model.rum_exclusion_filter_update_attributes import RUMExclusionFilterUpdateAttributes
from datadog_api_client.v2.model.rum_exclusion_filter_update_data import RUMExclusionFilterUpdateData
from datadog_api_client.v2.model.rum_exclusion_filter_update_request import RUMExclusionFilterUpdateRequest
from uuid import UUID

# there is a valid "rum_exclusion_filter" in the system
RUM_EXCLUSION_FILTER_DATA_ID = environ["RUM_EXCLUSION_FILTER_DATA_ID"]

body = RUMExclusionFilterUpdateRequest(
    data=RUMExclusionFilterUpdateData(
        id=RUM_EXCLUSION_FILTER_DATA_ID,
        type=RUMExclusionFilterType.EXCLUSION_FILTERS,
        attributes=RUMExclusionFilterUpdateAttributes(
            enabled=False,
            name="Example-RUM-Retention-Filter-updated",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = RUMRetentionFiltersApi(api_client)
    response = api_instance.update_exclusion_filter(
        app_id=UUID("a33671aa-24fd-4dcd-ba4b-5bbdbafe7690"), ef_id=RUM_EXCLUSION_FILTER_DATA_ID, body=body
    )

    print(response)
