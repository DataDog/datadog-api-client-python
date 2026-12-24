# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.dataset_aggregation import DatasetAggregation
    from datadog_api_client.v1_20270101.model.events_aggregator import EventsAggregator


class DatasetCompute(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.dataset_aggregation import DatasetAggregation

        return {
            "aggregation": (DatasetAggregation,),
            "column": (str,),
            "interval": (float,),
            "name": (str,),
        }

    attribute_map = {
        "aggregation": "aggregation",
        "column": "column",
        "interval": "interval",
        "name": "name",
    }

    def __init__(
        self_,
        aggregation: Union[DatasetAggregation, str, EventsAggregator],
        name: str,
        column: Union[str, UnsetType] = unset,
        interval: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        Aggregation for a published analysis / managed resource query

        :param aggregation: Aggregation function for dataset queries.
        :type aggregation: DatasetAggregation

        :param column: The dataset column to aggregate over (may be undefined if the aggregator is 'count', in which case rows are counted)
        :type column: str, optional

        :param interval: The time bucket interval (in MS) to use if this is a time series query
        :type interval: float, optional

        :param name: The name for this aggregation when it appears in the output table, or when used in an expression
        :type name: str
        """
        if column is not unset:
            kwargs["column"] = column
        if interval is not unset:
            kwargs["interval"] = interval
        super().__init__(kwargs)

        self_.aggregation = aggregation
        self_.name = name
