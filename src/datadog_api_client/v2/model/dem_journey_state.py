# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.dem_journey_signal import DemJourneySignal


class DemJourneyState(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.dem_journey_signal import DemJourneySignal

        return {
            "kind": (str,),
            "last_changed_at": (datetime,),
            "signals": ([DemJourneySignal],),
        }

    attribute_map = {
        "kind": "kind",
        "last_changed_at": "last_changed_at",
        "signals": "signals",
    }

    def __init__(
        self_,
        kind: Union[str, UnsetType] = unset,
        last_changed_at: Union[datetime, UnsetType] = unset,
        signals: Union[List[DemJourneySignal], UnsetType] = unset,
        **kwargs,
    ):
        """
        The current technical health of the journey, evaluated from its contributing signals. Technical health is separate from journey conversion and observed user outcomes. An unknown or no-data state doesn't indicate a specific cause.

        :param kind: The overall technical health category of the journey, such as ``good``. The list of categories can expand, so don't treat unrecognized values as healthy.
        :type kind: str, optional

        :param last_changed_at: The time of the most recent change to the health category, if available. This value doesn't reflect when each contributing metric was observed.
        :type last_changed_at: datetime, optional

        :param signals: The technical signals that contribute to this health state. This list doesn't include every configured relationship and isn't a count of triggered monitors.
        :type signals: [DemJourneySignal], optional
        """
        if kind is not unset:
            kwargs["kind"] = kind
        if last_changed_at is not unset:
            kwargs["last_changed_at"] = last_changed_at
        if signals is not unset:
            kwargs["signals"] = signals
        super().__init__(kwargs)
