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


class EventsContext(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "context_event": (str,),
            "to_event": (str,),
        }

    attribute_map = {
        "context_event": "context_event",
        "to_event": "to_event",
    }

    def __init__(
        self_, context_event: Union[str, UnsetType] = unset, to_event: Union[str, UnsetType] = unset, **kwargs
    ):
        """
        Used to support view-in-context on the events stream

        :param context_event: The event-id to highlight in context in the stream
        :type context_event: str, optional

        :param to_event: An event-id sent to the back-end, cuts off logs results at a given event. This makes it possible to only show N logs before the context_event
        :type to_event: str, optional
        """
        if context_event is not unset:
            kwargs["context_event"] = context_event
        if to_event is not unset:
            kwargs["to_event"] = to_event
        super().__init__(kwargs)
