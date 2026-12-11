# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_rum.v2.model.rum_timeseries_aggregations import RUMTimeseriesAggregations


class RUMTimeseriesAggregateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_timeseries_aggregations import RUMTimeseriesAggregations

        return {
            "aggregations": (RUMTimeseriesAggregations,),
            "count": (int,),
            "name": (str,),
            "schema": (str,),
        }

    attribute_map = {
        "aggregations": "aggregations",
        "count": "count",
        "name": "name",
        "schema": "schema",
    }

    def __init__(self_, aggregations: RUMTimeseriesAggregations, count: int, name: str, schema: str, **kwargs):
        """
        Aggregations for the requested session timeseries.

        :param aggregations: Aggregation results keyed by value column name.
        :type aggregations: RUMTimeseriesAggregations

        :param count: Number of timestamps included in the aggregation window.
        :type count: int

        :param name: Requested timeseries name.
        :type name: str

        :param schema: Stored timeseries schema ( ``object-v2`` ).
        :type schema: str
        """
        super().__init__(kwargs)

        self_.aggregations = aggregations
        self_.count = count
        self_.name = name
        self_.schema = schema
