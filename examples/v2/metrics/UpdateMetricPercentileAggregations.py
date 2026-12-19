"""
Update percentile aggregations returns "OK" response
"""

from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.model.metric_percentile_aggregation_request import MetricPercentileAggregationRequest
from datadog_api_client.v2.model.metric_percentile_aggregation_request_attributes import (
    MetricPercentileAggregationRequestAttributes,
)
from datadog_api_client.v2.model.metric_percentile_aggregation_request_data import (
    MetricPercentileAggregationRequestData,
)
from datadog_api_client.v2.model.metric_percentile_aggregation_type import MetricPercentileAggregationType

body = MetricPercentileAggregationRequest(
    data=MetricPercentileAggregationRequestData(
        attributes=MetricPercentileAggregationRequestAttributes(
            enabled=True,
        ),
        type=MetricPercentileAggregationType.PERCENTILE_AGGREGATIONS,
    ),
)

configuration = Configuration()
with ApiClient(configuration) as api_client:
    api_instance = MetricsApi(api_client)
    response = api_instance.update_metric_percentile_aggregations(metric_name="metric_name", body=body)

    print(response)
