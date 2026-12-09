"""
Resume a Bits AI investigation returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_ai_api import BitsAIApi
from datadog_api_client.v2.model.resume_investigation_request import ResumeInvestigationRequest
from datadog_api_client.v2.model.resume_investigation_request_data import ResumeInvestigationRequestData
from datadog_api_client.v2.model.resume_investigation_request_data_attributes import (
    ResumeInvestigationRequestDataAttributes,
)
from datadog_api_client.v2.model.resume_investigation_request_type import ResumeInvestigationRequestType

body = ResumeInvestigationRequest(
    data=ResumeInvestigationRequestData(
        attributes=ResumeInvestigationRequestDataAttributes(
            message="Check the deployment timeline.",
        ),
        type=ResumeInvestigationRequestType.RESUME_INVESTIGATION_REQUEST,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["resume_investigation"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsAIApi(api_client)
    response = api_instance.resume_investigation(id="id", body=body)

    print(response)
