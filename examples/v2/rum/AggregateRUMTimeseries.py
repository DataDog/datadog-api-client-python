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
        session_id=UUID("2e3e5d49-2833-4fdf-944d-dc73cd6676c8"),
        application_id=UUID("134f6c05-7da5-42bf-93d6-5f8f17166b21"),
        timeseries_name=RUMTimeseriesName.CPU,
        _from=1785924000000,
        to=1785924001000,
        aggregations=[
            RUMTimeseriesAggregation.MIN,
            RUMTimeseriesAggregation.MAX,
        ],
    )

    print(response)
