"""
Delete a holdout returns "The holdout was deleted." response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.experiments_api import ExperimentsApi

# there is a valid "holdout" in the system
HOLDOUT_DATA_ID = environ["HOLDOUT_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ExperimentsApi(api_client)
    api_instance.delete_holdout(
        holdout_id=HOLDOUT_DATA_ID,
    )
