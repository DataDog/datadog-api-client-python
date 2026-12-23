"""
Update an incident timestamp override returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_timestamp_override_patch_data_attributes_request import (
    IncidentTimestampOverridePatchDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_timestamp_override_patch_data_request import (
    IncidentTimestampOverridePatchDataRequest,
)
from datadog_api_client.v2.model.incident_timestamp_override_patch_request import IncidentTimestampOverridePatchRequest
from datadog_api_client.v2.model.incident_timestamp_override_type import IncidentTimestampOverrideType
from datetime import datetime
from dateutil.tz import tzutc
from uuid import UUID

body = IncidentTimestampOverridePatchRequest(
    data=IncidentTimestampOverridePatchDataRequest(
        id=UUID("00000000-0000-0000-0000-000000000000"),
        type=IncidentTimestampOverrideType.INCIDENTS_TIMESTAMP_OVERRIDES,
        attributes=IncidentTimestampOverridePatchDataAttributesRequest(
            timestamp_value=datetime(2024, 1, 1, 10, 0, tzinfo=tzutc()),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_timestamp_override"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.update_timestamp_override(
        incident_id="incident_id", id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body
    )

    print(response)
