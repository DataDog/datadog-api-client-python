"""
Cancel holdout run returns "The analysis run was canceled." response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.experiments_api import ExperimentsApi
from uuid import UUID

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ExperimentsApi(api_client)
    api_instance.cancel_holdout_run(
        holdout_id=UUID("f1f2f3f4-0000-0000-0000-000000000000"),
    )
