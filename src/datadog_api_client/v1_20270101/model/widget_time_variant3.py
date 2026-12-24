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
    from datadog_api_client.v1_20270101.model.widget_calendar_aligned_span_type import WidgetCalendarAlignedSpanType


class WidgetTimeVariant3(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_calendar_aligned_span_type import WidgetCalendarAlignedSpanType

        return {
            "hide_incomplete_cost_data": (bool,),
            "offset": (float,),
            "type": (WidgetCalendarAlignedSpanType,),
        }

    attribute_map = {
        "hide_incomplete_cost_data": "hide_incomplete_cost_data",
        "offset": "offset",
        "type": "type",
    }

    def __init__(
        self_,
        offset: float,
        type: WidgetCalendarAlignedSpanType,
        hide_incomplete_cost_data: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Widget Time Variant3.

        :param hide_incomplete_cost_data: Hide incomplete cost data.
        :type hide_incomplete_cost_data: bool, optional

        :param offset: Offset.
        :type offset: float

        :param type: Calendar-aligned time span type discriminator.
        :type type: WidgetCalendarAlignedSpanType
        """
        if hide_incomplete_cost_data is not unset:
            kwargs["hide_incomplete_cost_data"] = hide_incomplete_cost_data
        super().__init__(kwargs)

        self_.offset = offset
        self_.type = type
