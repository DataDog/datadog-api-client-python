# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SignalGroupingStrategySort(ModelSimple):
    """
    Field and direction used to sort signal grouping strategies.

    :param value: If omitted defaults to "name". Must be one of ["name", "-name", "updated_at", "-updated_at", "created_at", "-created_at", "strategy_type", "-strategy_type", "lookback", "-lookback"].
    :type value: str
    """

    allowed_values = {
        "name",
        "-name",
        "updated_at",
        "-updated_at",
        "created_at",
        "-created_at",
        "strategy_type",
        "-strategy_type",
        "lookback",
        "-lookback",
    }
    NAME_ASCENDING: ClassVar["SignalGroupingStrategySort"]
    NAME_DESCENDING: ClassVar["SignalGroupingStrategySort"]
    UPDATED_AT_ASCENDING: ClassVar["SignalGroupingStrategySort"]
    UPDATED_AT_DESCENDING: ClassVar["SignalGroupingStrategySort"]
    CREATED_AT_ASCENDING: ClassVar["SignalGroupingStrategySort"]
    CREATED_AT_DESCENDING: ClassVar["SignalGroupingStrategySort"]
    STRATEGY_TYPE_ASCENDING: ClassVar["SignalGroupingStrategySort"]
    STRATEGY_TYPE_DESCENDING: ClassVar["SignalGroupingStrategySort"]
    LOOKBACK_ASCENDING: ClassVar["SignalGroupingStrategySort"]
    LOOKBACK_DESCENDING: ClassVar["SignalGroupingStrategySort"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SignalGroupingStrategySort.NAME_ASCENDING = SignalGroupingStrategySort("name")
SignalGroupingStrategySort.NAME_DESCENDING = SignalGroupingStrategySort("-name")
SignalGroupingStrategySort.UPDATED_AT_ASCENDING = SignalGroupingStrategySort("updated_at")
SignalGroupingStrategySort.UPDATED_AT_DESCENDING = SignalGroupingStrategySort("-updated_at")
SignalGroupingStrategySort.CREATED_AT_ASCENDING = SignalGroupingStrategySort("created_at")
SignalGroupingStrategySort.CREATED_AT_DESCENDING = SignalGroupingStrategySort("-created_at")
SignalGroupingStrategySort.STRATEGY_TYPE_ASCENDING = SignalGroupingStrategySort("strategy_type")
SignalGroupingStrategySort.STRATEGY_TYPE_DESCENDING = SignalGroupingStrategySort("-strategy_type")
SignalGroupingStrategySort.LOOKBACK_ASCENDING = SignalGroupingStrategySort("lookback")
SignalGroupingStrategySort.LOOKBACK_DESCENDING = SignalGroupingStrategySort("-lookback")
