"""
Aggregate RUM session timeseries returns "Successful response" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.rum_api import RUMApi
from datadog_api_client.v2.model.rum_timeseries_aggregation import RUMTimeseriesAggregation
from datadog_api_client.v2.model.rum_timeseries_name import RUMTimeseriesName
from uuid import UUID

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = RUMApi(api_client)
    response = api_instance.aggregate_rum_timeseries(
        session_id=UUID("00000000-0000-0000-0000-000000000000"),
        application_id=UUID("15941ba1-e256-4701-9443-96c824b13e88"),
        timeseries_name=RUMTimeseriesName.CPU,
        _from=1785924000000,
        to=1785924001000,
        aggregations=[
            RUMTimeseriesAggregation.MIN,
            RUMTimeseriesAggregation.MAX,
        ],
    )

    print(response)
