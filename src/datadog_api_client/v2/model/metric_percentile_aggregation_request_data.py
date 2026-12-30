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
    from datadog_api_client.v2.model.metric_percentile_aggregation_request_attributes import (
        MetricPercentileAggregationRequestAttributes,
    )
    from datadog_api_client.v2.model.metric_percentile_aggregation_type import MetricPercentileAggregationType


class MetricPercentileAggregationRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_percentile_aggregation_request_attributes import (
            MetricPercentileAggregationRequestAttributes,
        )
        from datadog_api_client.v2.model.metric_percentile_aggregation_type import MetricPercentileAggregationType

        return {
            "attributes": (MetricPercentileAggregationRequestAttributes,),
            "type": (MetricPercentileAggregationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: MetricPercentileAggregationRequestAttributes, type: MetricPercentileAggregationType, **kwargs
    ):
        """
        A percentile aggregation update for one distribution metric.

        :param attributes: The requested percentile aggregation setting.
        :type attributes: MetricPercentileAggregationRequestAttributes

        :param type: The type of percentile aggregation resource.
        :type type: MetricPercentileAggregationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
