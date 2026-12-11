"""
Steer a Bits AI investigation returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.bits_ai_api import BitsAIApi
from datadog_api_client.v2.model.steer_investigation_request import SteerInvestigationRequest
from datadog_api_client.v2.model.steer_investigation_request_data import SteerInvestigationRequestData
from datadog_api_client.v2.model.steer_investigation_request_data_attributes import (
    SteerInvestigationRequestDataAttributes,
)
from datadog_api_client.v2.model.steer_investigation_request_type import SteerInvestigationRequestType

body = SteerInvestigationRequest(
    data=SteerInvestigationRequestData(
        attributes=SteerInvestigationRequestDataAttributes(
            message="Focus on the checkout service.",
        ),
        type=SteerInvestigationRequestType.STEER_INVESTIGATION_REQUEST,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["steer_investigation"] = True
with ApiClient(configuration) as api_client:
    api_instance = BitsAIApi(api_client)
    response = api_instance.steer_investigation(id="id", body=body)

    print(response)
