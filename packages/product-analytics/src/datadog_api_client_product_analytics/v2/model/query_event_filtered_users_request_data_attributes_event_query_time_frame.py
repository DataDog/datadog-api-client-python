# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class QueryEventFilteredUsersRequestDataAttributesEventQueryTimeFrame(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "end": (int,),
            "start": (int,),
        }

    attribute_map = {
        "end": "end",
        "start": "start",
    }

    def __init__(self_, end: Union[int, UnsetType] = unset, start: Union[int, UnsetType] = unset, **kwargs):
        """
        The time window of the event query, as Unix timestamps in milliseconds.

        :param end: End of the time frame as a Unix timestamp in milliseconds. ``0`` means now.
        :type end: int, optional

        :param start: Start of the time frame as a Unix timestamp in milliseconds. It must not be after ``end``.
        :type start: int, optional
        """
        if end is not unset:
            kwargs["end"] = end
        if start is not unset:
            kwargs["start"] = start
        super().__init__(kwargs)
