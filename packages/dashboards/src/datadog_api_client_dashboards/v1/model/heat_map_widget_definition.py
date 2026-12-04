# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_dashboards.v1.model.widget_custom_link import WidgetCustomLink
    from datadog_api_client_dashboards.v1.model.widget_event import WidgetEvent
    from datadog_api_client_dashboards.v1.model.widget_marker import WidgetMarker
    from datadog_api_client_dashboards.v1.model.heat_map_widget_request import HeatMapWidgetRequest
    from datadog_api_client_dashboards.v1.model.widget_time import WidgetTime
    from datadog_api_client_dashboards.v1.model.widget_text_align import WidgetTextAlign
    from datadog_api_client_dashboards.v1.model.heat_map_widget_definition_type import HeatMapWidgetDefinitionType
    from datadog_api_client_dashboards.v1.model.heat_map_widget_x_axis import HeatMapWidgetXAxis
    from datadog_api_client_dashboards.v1.model.widget_axis import WidgetAxis
    from datadog_api_client_dashboards.v1.model.widget_legacy_live_span import WidgetLegacyLiveSpan
    from datadog_api_client_dashboards.v1.model.widget_new_live_span import WidgetNewLiveSpan
    from datadog_api_client_dashboards.v1.model.widget_new_fixed_span import WidgetNewFixedSpan


class HeatMapWidgetDefinition(ModelNormal):
    validations = {
        "requests": {
            "max_items": 1,
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_dashboards.v1.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client_dashboards.v1.model.widget_event import WidgetEvent
        from datadog_api_client_dashboards.v1.model.widget_marker import WidgetMarker
        from datadog_api_client_dashboards.v1.model.heat_map_widget_request import HeatMapWidgetRequest
        from datadog_api_client_dashboards.v1.model.widget_time import WidgetTime
        from datadog_api_client_dashboards.v1.model.widget_text_align import WidgetTextAlign
        from datadog_api_client_dashboards.v1.model.heat_map_widget_definition_type import HeatMapWidgetDefinitionType
        from datadog_api_client_dashboards.v1.model.heat_map_widget_x_axis import HeatMapWidgetXAxis
        from datadog_api_client_dashboards.v1.model.widget_axis import WidgetAxis

        return {
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "events": ([WidgetEvent],),
            "legend_size": (str,),
            "markers": ([WidgetMarker],),
            "requests": ([HeatMapWidgetRequest],),
            "show_legend": (bool,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (HeatMapWidgetDefinitionType,),
            "xaxis": (HeatMapWidgetXAxis,),
            "yaxis": (WidgetAxis,),
        }

    attribute_map = {
        "custom_links": "custom_links",
        "description": "description",
        "events": "events",
        "legend_size": "legend_size",
        "markers": "markers",
        "requests": "requests",
        "show_legend": "show_legend",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
        "xaxis": "xaxis",
        "yaxis": "yaxis",
    }

    def __init__(
        self_,
        requests: List[HeatMapWidgetRequest],
        type: HeatMapWidgetDefinitionType,
        custom_links: Union[List[WidgetCustomLink], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        events: Union[List[WidgetEvent], UnsetType] = unset,
        legend_size: Union[str, UnsetType] = unset,
        markers: Union[List[WidgetMarker], UnsetType] = unset,
        show_legend: Union[bool, UnsetType] = unset,
        time: Union[WidgetTime, WidgetLegacyLiveSpan, WidgetNewLiveSpan, WidgetNewFixedSpan, UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        title_align: Union[WidgetTextAlign, UnsetType] = unset,
        title_size: Union[str, UnsetType] = unset,
        xaxis: Union[HeatMapWidgetXAxis, UnsetType] = unset,
        yaxis: Union[WidgetAxis, UnsetType] = unset,
        **kwargs,
    ):
        """
        The heat map visualization shows metrics aggregated across many tags, such as hosts. The more hosts that have a particular value, the darker that square is.

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param events: List of widget events. Deprecated - Use ``overlay`` request type instead. **Deprecated**.
        :type events: [WidgetEvent], optional

        :param legend_size: Available legend sizes for a widget. Should be one of "0", "2", "4", "8", "16", or "auto".
        :type legend_size: str, optional

        :param markers: List of markers.
        :type markers: [WidgetMarker], optional

        :param requests: List of widget types.
        :type requests: [HeatMapWidgetRequest]

        :param show_legend: Whether or not to display the legend on this widget.
        :type show_legend: bool, optional

        :param time: Time setting for the widget.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: How to align the text on the widget.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type of the heat map widget.
        :type type: HeatMapWidgetDefinitionType

        :param xaxis: X Axis controls for the heat map widget.
        :type xaxis: HeatMapWidgetXAxis, optional

        :param yaxis: Axis controls for the widget.
        :type yaxis: WidgetAxis, optional
        """
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
        if events is not unset:
            kwargs["events"] = events
        if legend_size is not unset:
            kwargs["legend_size"] = legend_size
        if markers is not unset:
            kwargs["markers"] = markers
        if show_legend is not unset:
            kwargs["show_legend"] = show_legend
        if time is not unset:
            kwargs["time"] = time
        if title is not unset:
            kwargs["title"] = title
        if title_align is not unset:
            kwargs["title_align"] = title_align
        if title_size is not unset:
            kwargs["title_size"] = title_size
        if xaxis is not unset:
            kwargs["xaxis"] = xaxis
        if yaxis is not unset:
            kwargs["yaxis"] = yaxis
        super().__init__(kwargs)

        self_.requests = requests
        self_.type = type
