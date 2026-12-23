# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricPercentileAggregationType(ModelSimple):
    """
    The type of percentile aggregation resource.

    :param value: If omitted defaults to "percentile_aggregations". Must be one of ["percentile_aggregations"].
    :type value: str
    """

    allowed_values = {
        "percentile_aggregations",
    }
    PERCENTILE_AGGREGATIONS: ClassVar["MetricPercentileAggregationType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricPercentileAggregationType.PERCENTILE_AGGREGATIONS = MetricPercentileAggregationType("percentile_aggregations")
