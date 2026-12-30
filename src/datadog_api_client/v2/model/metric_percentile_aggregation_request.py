# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.metric_percentile_aggregation_request_data import (
        MetricPercentileAggregationRequestData,
    )


class MetricPercentileAggregationRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_percentile_aggregation_request_data import (
            MetricPercentileAggregationRequestData,
        )

        return {
            "data": (MetricPercentileAggregationRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: MetricPercentileAggregationRequestData, **kwargs):
        """
        A request to enable or disable percentile aggregations for one distribution metric.

        :param data: A percentile aggregation update for one distribution metric.
        :type data: MetricPercentileAggregationRequestData
        """
        super().__init__(kwargs)

        self_.data = data
