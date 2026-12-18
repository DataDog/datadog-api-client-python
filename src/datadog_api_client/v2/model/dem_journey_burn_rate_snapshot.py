# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


class DemJourneyBurnRateSnapshot(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "error_budget_consumed": (float,),
            "indexed_at": (datetime,),
            "timeframe": (str,),
            "value": (float,),
        }

    attribute_map = {
        "error_budget_consumed": "error_budget_consumed",
        "indexed_at": "indexed_at",
        "timeframe": "timeframe",
        "value": "value",
    }

    def __init__(
        self_,
        error_budget_consumed: Union[float, UnsetType] = unset,
        indexed_at: Union[datetime, UnsetType] = unset,
        timeframe: Union[str, UnsetType] = unset,
        value: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        The stored SLO burn-rate snapshot, if available. This detail is returned when you get a single journey and can be omitted from search results. An omitted numeric field doesn't mean the value is zero.

        :param error_budget_consumed: The percentage of the error budget consumed over the snapshot window. For example, ``12.5`` means 12.5% of the budget is consumed. Values above 100 indicate that the budget is exceeded.
        :type error_budget_consumed: float, optional

        :param indexed_at: The time this snapshot was computed or stored, if available. Use this value to assess the freshness of the snapshot, independent of the requested analysis window.
        :type indexed_at: datetime, optional

        :param timeframe: Window over which this burn rate and budget-consumed value were computed.
        :type timeframe: str, optional

        :param value: The burn rate as a multiple of the sustainable error rate. A value of 1 means the error budget is being consumed at exactly the sustainable rate. This value isn't a percentage of budget consumed.
        :type value: float, optional
        """
        if error_budget_consumed is not unset:
            kwargs["error_budget_consumed"] = error_budget_consumed
        if indexed_at is not unset:
            kwargs["indexed_at"] = indexed_at
        if timeframe is not unset:
            kwargs["timeframe"] = timeframe
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)
