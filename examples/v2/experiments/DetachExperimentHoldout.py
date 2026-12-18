"""
Detach a holdout from an experiment returns "The holdout was detached." response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.experiments_api import ExperimentsApi

# there is a valid "configured_experiment" in the system
CONFIGURED_EXPERIMENT_DATA_ID = environ["CONFIGURED_EXPERIMENT_DATA_ID"]

# there is a valid "holdout_with_experiment" in the system
HOLDOUT_WITH_EXPERIMENT_DATA_ID = environ["HOLDOUT_WITH_EXPERIMENT_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ExperimentsApi(api_client)
    api_instance.detach_experiment_holdout(
        experiment_id=CONFIGURED_EXPERIMENT_DATA_ID,
        holdout_id=HOLDOUT_WITH_EXPERIMENT_DATA_ID,
    )
