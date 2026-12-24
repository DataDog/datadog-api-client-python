# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class EventsAggregatorEnum(ModelSimple):
    """
    Events Aggregator Enum.

    :param value: Must be one of ["min", "avg", "sum", "max", "median", "delta", "latest", "cardinality", "earliest", "most_frequent", "count", "any"].
    :type value: str
    """

    allowed_values = {
        "min",
        "avg",
        "sum",
        "max",
        "median",
        "delta",
        "latest",
        "cardinality",
        "earliest",
        "most_frequent",
        "count",
        "any",
    }
    MIN: ClassVar["EventsAggregatorEnum"]
    AVG: ClassVar["EventsAggregatorEnum"]
    SUM: ClassVar["EventsAggregatorEnum"]
    MAX: ClassVar["EventsAggregatorEnum"]
    MEDIAN: ClassVar["EventsAggregatorEnum"]
    DELTA: ClassVar["EventsAggregatorEnum"]
    LATEST: ClassVar["EventsAggregatorEnum"]
    CARDINALITY: ClassVar["EventsAggregatorEnum"]
    EARLIEST: ClassVar["EventsAggregatorEnum"]
    MOST_FREQUENT: ClassVar["EventsAggregatorEnum"]
    COUNT: ClassVar["EventsAggregatorEnum"]
    ANY: ClassVar["EventsAggregatorEnum"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


EventsAggregatorEnum.MIN = EventsAggregatorEnum("min")
EventsAggregatorEnum.AVG = EventsAggregatorEnum("avg")
EventsAggregatorEnum.SUM = EventsAggregatorEnum("sum")
EventsAggregatorEnum.MAX = EventsAggregatorEnum("max")
EventsAggregatorEnum.MEDIAN = EventsAggregatorEnum("median")
EventsAggregatorEnum.DELTA = EventsAggregatorEnum("delta")
EventsAggregatorEnum.LATEST = EventsAggregatorEnum("latest")
EventsAggregatorEnum.CARDINALITY = EventsAggregatorEnum("cardinality")
EventsAggregatorEnum.EARLIEST = EventsAggregatorEnum("earliest")
EventsAggregatorEnum.MOST_FREQUENT = EventsAggregatorEnum("most_frequent")
EventsAggregatorEnum.COUNT = EventsAggregatorEnum("count")
EventsAggregatorEnum.ANY = EventsAggregatorEnum("any")
