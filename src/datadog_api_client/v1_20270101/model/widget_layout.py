# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class WidgetLayout(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "height": (float,),
            "is_column_break": (bool,),
            "parent": (float, none_type),
            "width": (float,),
            "x": (float,),
            "y": (float,),
        }

    attribute_map = {
        "height": "height",
        "is_column_break": "is_column_break",
        "parent": "parent",
        "width": "width",
        "x": "x",
        "y": "y",
    }

    def __init__(
        self_,
        x: float,
        y: float,
        height: Union[float, UnsetType] = unset,
        is_column_break: Union[bool, UnsetType] = unset,
        parent: Union[float, none_type, UnsetType] = unset,
        width: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        The layout for a widget on a ``free`` or **new dashboard layout** dashboard.

        :param height: The height of the widget.
        :type height: float, optional

        :param is_column_break: Whether the widget should be the first one on the second column in high density or not.
        :type is_column_break: bool, optional

        :param parent: Optional parent container layout identifier.
        :type parent: float, none_type, optional

        :param width: The width of the widget.
        :type width: float, optional

        :param x: The position of the widget on the x (horizontal) axis.
        :type x: float

        :param y: The position of the widget on the y (vertical) axis.
        :type y: float
        """
        if height is not unset:
            kwargs["height"] = height
        if is_column_break is not unset:
            kwargs["is_column_break"] = is_column_break
        if parent is not unset:
            kwargs["parent"] = parent
        if width is not unset:
            kwargs["width"] = width
        super().__init__(kwargs)

        self_.x = x
        self_.y = y
