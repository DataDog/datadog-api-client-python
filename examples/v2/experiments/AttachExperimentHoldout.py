"""
Attach a holdout to an experiment returns "The holdout was attached." response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.experiments_api import ExperimentsApi
from datadog_api_client.v2.model.experiments_attach_experiment_holdout_v2_request import (
    ExperimentsAttachExperimentHoldoutV2Request,
)
from datadog_api_client.v2.model.experiments_attach_experiment_holdout_v2_request_data import (
    ExperimentsAttachExperimentHoldoutV2RequestData,
)
from datadog_api_client.v2.model.experiments_experiment_holdout_v2_dto_data_type import (
    ExperimentsExperimentHoldoutV2DTODataType,
)

# there is a valid "configured_experiment" in the system
CONFIGURED_EXPERIMENT_DATA_ID = environ["CONFIGURED_EXPERIMENT_DATA_ID"]

# there is a valid "holdout" in the system
HOLDOUT_DATA_ID = environ["HOLDOUT_DATA_ID"]

body = ExperimentsAttachExperimentHoldoutV2Request(
    data=ExperimentsAttachExperimentHoldoutV2RequestData(
        id=HOLDOUT_DATA_ID,
        type=ExperimentsExperimentHoldoutV2DTODataType.EXPERIMENT_HOLDOUTS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ExperimentsApi(api_client)
    api_instance.attach_experiment_holdout(experiment_id=CONFIGURED_EXPERIMENT_DATA_ID, body=body)
