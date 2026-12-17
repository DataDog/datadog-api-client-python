"""
Update a Model Lab run returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.model_lab_api_api import ModelLabAPIApi
from datadog_api_client.v2.model.model_lab_run_type import ModelLabRunType
from datadog_api_client.v2.model.model_lab_run_update_data_attributes_request import (
    ModelLabRunUpdateDataAttributesRequest,
)
from datadog_api_client.v2.model.model_lab_run_update_data_request import ModelLabRunUpdateDataRequest
from datadog_api_client.v2.model.model_lab_run_update_request import ModelLabRunUpdateRequest

body = ModelLabRunUpdateRequest(
    data=ModelLabRunUpdateDataRequest(
        id="42",
        type=ModelLabRunType.RUNS,
        attributes=ModelLabRunUpdateDataAttributesRequest(
            name="llama-8b sweep 3",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_model_lab_run"] = True
with ApiClient(configuration) as api_client:
    api_instance = ModelLabAPIApi(api_client)
    response = api_instance.update_model_lab_run(run_id=42, body=body)

    print(response)
