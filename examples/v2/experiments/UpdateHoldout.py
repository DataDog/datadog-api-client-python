"""
Update a holdout returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.experiments_api import ExperimentsApi
from datadog_api_client.v2.model.experiments_holdout_v2_dto_data_type import ExperimentsHoldoutV2DTODataType
from datadog_api_client.v2.model.experiments_update_holdout_v2_request import ExperimentsUpdateHoldoutV2Request
from datadog_api_client.v2.model.experiments_update_holdout_v2_request_data import ExperimentsUpdateHoldoutV2RequestData
from datadog_api_client.v2.model.experiments_update_holdout_v2_request_data_attributes import (
    ExperimentsUpdateHoldoutV2RequestDataAttributes,
)

# there is a valid "holdout" in the system
HOLDOUT_DATA_ID = environ["HOLDOUT_DATA_ID"]

body = ExperimentsUpdateHoldoutV2Request(
    data=ExperimentsUpdateHoldoutV2RequestData(
        attributes=ExperimentsUpdateHoldoutV2RequestDataAttributes(
            name="holdout-14bb9543f523edde-updated",
        ),
        id=HOLDOUT_DATA_ID,
        type=ExperimentsHoldoutV2DTODataType.HOLDOUTS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ExperimentsApi(api_client)
    response = api_instance.update_holdout(holdout_id=HOLDOUT_DATA_ID, body=body)

    print(response)
