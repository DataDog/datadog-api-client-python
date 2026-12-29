"""
Update an incident transition form returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_transition_form_patch_data_attributes_request import (
    IncidentTransitionFormPatchDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_transition_form_patch_data_request import (
    IncidentTransitionFormPatchDataRequest,
)
from datadog_api_client.v2.model.incident_transition_form_patch_request import IncidentTransitionFormPatchRequest
from datadog_api_client.v2.model.incident_transition_form_type import IncidentTransitionFormType

# there is a valid "incident_transition_form" in the system
INCIDENT_TRANSITION_FORM_DATA_ID = environ["INCIDENT_TRANSITION_FORM_DATA_ID"]

body = IncidentTransitionFormPatchRequest(
    data=IncidentTransitionFormPatchDataRequest(
        id=INCIDENT_TRANSITION_FORM_DATA_ID,
        type=IncidentTransitionFormType.TRANSITION_FORMS,
        attributes=IncidentTransitionFormPatchDataAttributesRequest(
            elements=[],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_incident_transition_form"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.update_incident_transition_form(
        transition_form_id=INCIDENT_TRANSITION_FORM_DATA_ID, body=body
    )

    print(response)
