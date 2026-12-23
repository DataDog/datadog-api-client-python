"""
Create an incident ServiceNow record returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_service_now_record_data_attributes_request import (
    IncidentServiceNowRecordDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_service_now_record_data_request import IncidentServiceNowRecordDataRequest
from datadog_api_client.v2.model.incident_service_now_record_prompt_type import IncidentServiceNowRecordPromptType
from datadog_api_client.v2.model.incident_service_now_record_request import IncidentServiceNowRecordRequest

body = IncidentServiceNowRecordRequest(
    data=IncidentServiceNowRecordDataRequest(
        type=IncidentServiceNowRecordPromptType.INCIDENT_SERVICENOW_RECORD_PROMPT,
        attributes=IncidentServiceNowRecordDataAttributesRequest(
            instance_name="my-instance",
            assignment_group="IT Support",
            configuration_item_mapping="my-service",
            record_id="abc123def456",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_incident_service_now_record"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.create_incident_service_now_record(incident_id="incident_id", body=body)

    print(response)
