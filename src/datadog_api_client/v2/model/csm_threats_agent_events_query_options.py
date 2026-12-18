# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class CSMThreatsAgentEventsQueryOptions(ModelNormal):
    validations = {
        "time_offset": {
            "inclusive_maximum": 64800,
            "inclusive_minimum": -64800,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "time_offset": (int,),
        }

    attribute_map = {
        "time_offset": "time_offset",
    }

    def __init__(self_, time_offset: Union[int, UnsetType] = unset, **kwargs):
        """
        Global query options that are used during the query.

        :param time_offset: Time offset from UTC (in seconds) used to resolve date math rounding in ``from`` and ``to``
            (such as ``now/d`` ) and dates without an explicit timezone. It can be combined with relative
            ``from`` and ``to`` values, but it does not shift durations such as ``now-15m``. Defaults to 0 (UTC).
            Must be between -64800 and 64800 (±18 hours).
        :type time_offset: int, optional
        """
        if time_offset is not unset:
            kwargs["time_offset"] = time_offset
        super().__init__(kwargs)
