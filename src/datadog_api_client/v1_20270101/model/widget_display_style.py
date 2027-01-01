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
    from datadog_api_client.v1_20270101.model.widget_display_style_display import WidgetDisplayStyleDisplay
    from datadog_api_client.v1_20270101.model.widget_display_style_scaling import WidgetDisplayStyleScaling
    from datadog_api_client.v1_20270101.model.widget_display_style_display_stacked import (
        WidgetDisplayStyleDisplayStacked,
    )
    from datadog_api_client.v1_20270101.model.widget_display_style_display_flat import WidgetDisplayStyleDisplayFlat


class WidgetDisplayStyle(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_display_style_display import WidgetDisplayStyleDisplay
        from datadog_api_client.v1_20270101.model.widget_display_style_scaling import WidgetDisplayStyleScaling

        return {
            "display": (WidgetDisplayStyleDisplay,),
            "palette": (str,),
            "scaling": (WidgetDisplayStyleScaling,),
        }

    attribute_map = {
        "display": "display",
        "palette": "palette",
        "scaling": "scaling",
    }

    def __init__(
        self_,
        display: Union[
            WidgetDisplayStyleDisplay, WidgetDisplayStyleDisplayStacked, WidgetDisplayStyleDisplayFlat, UnsetType
        ] = unset,
        palette: Union[str, UnsetType] = unset,
        scaling: Union[WidgetDisplayStyleScaling, UnsetType] = unset,
        **kwargs,
    ):
        """
        Visual style configuration for bar chart and toplist widgets.

        :param display: Widget Display Style Display.
        :type display: WidgetDisplayStyleDisplay, optional

        :param palette: Palette.
        :type palette: str, optional

        :param scaling: Widget Display Style Scaling.
        :type scaling: WidgetDisplayStyleScaling, optional
        """
        if display is not unset:
            kwargs["display"] = display
        if palette is not unset:
            kwargs["palette"] = palette
        if scaling is not unset:
            kwargs["scaling"] = scaling
        super().__init__(kwargs)
