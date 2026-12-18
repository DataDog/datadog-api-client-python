"""
Update experiment holdout evaluation order returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.experiments_api import ExperimentsApi
from datadog_api_client.v2.model.experiments_experiment_holdout_order_v2_dto_data_type import (
    ExperimentsExperimentHoldoutOrderV2DTODataType,
)
from datadog_api_client.v2.model.experiments_update_experiment_holdout_order_v2_request import (
    ExperimentsUpdateExperimentHoldoutOrderV2Request,
)
from datadog_api_client.v2.model.experiments_update_experiment_holdout_order_v2_request_data import (
    ExperimentsUpdateExperimentHoldoutOrderV2RequestData,
)
from datadog_api_client.v2.model.experiments_update_experiment_holdout_order_v2_request_data_attributes import (
    ExperimentsUpdateExperimentHoldoutOrderV2RequestDataAttributes,
)

# there is a valid "configured_experiment" in the system
CONFIGURED_EXPERIMENT_DATA_ID = environ["CONFIGURED_EXPERIMENT_DATA_ID"]

# there is a valid "holdout_with_experiment" in the system
HOLDOUT_WITH_EXPERIMENT_DATA_ID = environ["HOLDOUT_WITH_EXPERIMENT_DATA_ID"]

body = ExperimentsUpdateExperimentHoldoutOrderV2Request(
    data=ExperimentsUpdateExperimentHoldoutOrderV2RequestData(
        attributes=ExperimentsUpdateExperimentHoldoutOrderV2RequestDataAttributes(
            holdout_ids=[
                HOLDOUT_WITH_EXPERIMENT_DATA_ID,
            ],
        ),
        type=ExperimentsExperimentHoldoutOrderV2DTODataType.EXPERIMENT_HOLDOUT_ORDERS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ExperimentsApi(api_client)
    response = api_instance.update_experiment_holdout_order(experiment_id=CONFIGURED_EXPERIMENT_DATA_ID, body=body)

    print(response)
