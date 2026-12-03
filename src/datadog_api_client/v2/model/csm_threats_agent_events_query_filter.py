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


class CSMThreatsAgentEventsQueryFilter(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "_from": (str,),
            "include_internal_events": (bool,),
            "query": (str,),
            "to": (str,),
        }

    attribute_map = {
        "_from": "from",
        "include_internal_events": "include_internal_events",
        "query": "query",
        "to": "to",
    }

    def __init__(
        self_,
        _from: Union[str, UnsetType] = unset,
        include_internal_events: Union[bool, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
        to: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Search and filter query settings.

        :param _from: Minimum time for the requested events. Supports ISO 8601 dates, date math, and timestamps
            in milliseconds.
        :type _from: str, optional

        :param include_internal_events: Include internal agent events, such as heartbeats, rule set loads, self-tests, and activity dumps.
            By default, internal events are excluded, matching the Agent Events explorer.
        :type include_internal_events: bool, optional

        :param query: Search query following the event search syntax. The query is always scoped to
            Workload Protection agent events.
        :type query: str, optional

        :param to: Maximum time for the requested events. Supports ISO 8601 dates, date math, and timestamps
            in milliseconds.
        :type to: str, optional
        """
        if _from is not unset:
            kwargs["_from"] = _from
        if include_internal_events is not unset:
            kwargs["include_internal_events"] = include_internal_events
        if query is not unset:
            kwargs["query"] = query
        if to is not unset:
            kwargs["to"] = to
        super().__init__(kwargs)
