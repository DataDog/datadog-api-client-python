# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
)


class RecommendationsAggregateBucketValueTimeseriesPoint(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "time": (datetime,),
            "value": (float,),
        }

    attribute_map = {
        "time": "time",
        "value": "value",
    }

    def __init__(self_, time: datetime, value: float, **kwargs):
        """
        One point of a ``timeseries`` compute.

        :param time: Start of the point's interval. Intervals start at 00:00 UTC, so with ``interval: 1d`` each point
            is the UTC day of one generation.
        :type time: datetime

        :param value: The value for this point.
        :type value: float
        """
        super().__init__(kwargs)

        self_.time = time
        self_.value = value
