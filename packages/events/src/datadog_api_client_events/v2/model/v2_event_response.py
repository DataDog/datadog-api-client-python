# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_events.v2.model.v2_event import V2Event


class V2EventResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_events.v2.model.v2_event import V2Event

        return {
            "data": (V2Event,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[V2Event, UnsetType] = unset, **kwargs):
        """
        Get an event response.

        :param data: An event object.
        :type data: V2Event, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
