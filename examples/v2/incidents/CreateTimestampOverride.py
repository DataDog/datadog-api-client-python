"""
Create an incident timestamp override returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_timestamp_override_data_attributes_request import (
    IncidentTimestampOverrideDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_timestamp_override_data_request import IncidentTimestampOverrideDataRequest
from datadog_api_client.v2.model.incident_timestamp_override_request import IncidentTimestampOverrideRequest
from datadog_api_client.v2.model.incident_timestamp_override_type import IncidentTimestampOverrideType
from datadog_api_client.v2.model.incident_timestamp_type import IncidentTimestampType
from datetime import datetime
from dateutil.tz import tzutc

body = IncidentTimestampOverrideRequest(
    data=IncidentTimestampOverrideDataRequest(
        type=IncidentTimestampOverrideType.INCIDENTS_TIMESTAMP_OVERRIDES,
        attributes=IncidentTimestampOverrideDataAttributesRequest(
            timestamp_type=IncidentTimestampType.DETECTED,
            timestamp_value=datetime(2024, 1, 1, 10, 0, tzinfo=tzutc()),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_timestamp_override"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.create_timestamp_override(incident_id="incident_id", body=body)

    print(response)
