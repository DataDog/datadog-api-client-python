# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
    from datadog_api_client.v1_20270101.model.scatter_plot_legend_type import ScatterPlotLegendType
    from datadog_api_client.v1_20270101.model.scatterplot_requests import ScatterplotRequests
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.scatter_plot_widget_definition_type import ScatterPlotWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.widget_axis import WidgetAxis
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.scatter_plot_legend_type_automatic import ScatterPlotLegendTypeAutomatic
    from datadog_api_client.v1_20270101.model.sunburst_known_legend_none import SunburstKnownLegendNone
    from datadog_api_client.v1_20270101.model.scatterplot_requests_variant1 import ScatterplotRequestsVariant1
    from datadog_api_client.v1_20270101.model.scatterplot_requests_table import ScatterplotRequestsTable
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class ScatterPlotWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.scatter_plot_legend_type import ScatterPlotLegendType
        from datadog_api_client.v1_20270101.model.scatterplot_requests import ScatterplotRequests
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.scatter_plot_widget_definition_type import (
            ScatterPlotWidgetDefinitionType,
        )
        from datadog_api_client.v1_20270101.model.widget_axis import WidgetAxis

        return {
            "color_by_groups": ([str],),
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "legend": (ScatterPlotLegendType,),
            "notes": (str,),
            "palette": (str,),
            "requests": (ScatterplotRequests,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (ScatterPlotWidgetDefinitionType,),
            "xaxis": (WidgetAxis,),
            "yaxis": (WidgetAxis,),
        }

    attribute_map = {
        "color_by_groups": "color_by_groups",
        "custom_links": "custom_links",
        "description": "description",
        "legend": "legend",
        "notes": "notes",
        "palette": "palette",
        "requests": "requests",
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
        requests: Union[ScatterplotRequests, ScatterplotRequestsVariant1, ScatterplotRequestsTable],
        type: ScatterPlotWidgetDefinitionType,
        color_by_groups: Union[List[str], UnsetType] = unset,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        legend: Union[
            ScatterPlotLegendType, ScatterPlotLegendTypeAutomatic, SunburstKnownLegendNone, UnsetType
        ] = unset,
        notes: Union[str, UnsetType] = unset,
        palette: Union[str, UnsetType] = unset,
        time: Union[
            WidgetTime,
            WidgetTimeFixed,
            WidgetTimeLive,
            WidgetTimeVariant3,
            WidgetTimeLiveSpan,
            WidgetTimeVariant5,
            UnsetType,
        ] = unset,
        title: Union[str, UnsetType] = unset,
        title_align: Union[WidgetTextAlign, UnsetType] = unset,
        title_size: Union[str, UnsetType] = unset,
        xaxis: Union[WidgetAxis, UnsetType] = unset,
        yaxis: Union[WidgetAxis, UnsetType] = unset,
        **kwargs,
    ):
        """
        The scatter plot visualization allows you to graph a chosen scope over two different metrics with their respective aggregation.

        :param color_by_groups: Color by groups.
        :type color_by_groups: [str], optional

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param legend: Scatter Plot Legend Type.
        :type legend: ScatterPlotLegendType, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param palette: Color palette to apply to the widget. Supported values include ``datadog16`` , ``datadog32`` , ``semantic`` , ``classic`` , and ``dog_classic``. A guide to the available color palettes can be found at https://docs.datadoghq.com/dashboards/guide/widget_colors
        :type palette: str, optional

        :param requests: Scatterplot Requests.
        :type requests: ScatterplotRequests

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: ScatterPlotWidgetDefinitionType

        :param xaxis: Widget Axis.
        :type xaxis: WidgetAxis, optional

        :param yaxis: Widget Axis.
        :type yaxis: WidgetAxis, optional
        """
        if color_by_groups is not unset:
            kwargs["color_by_groups"] = color_by_groups
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
        if legend is not unset:
            kwargs["legend"] = legend
        if notes is not unset:
            kwargs["notes"] = notes
        if palette is not unset:
            kwargs["palette"] = palette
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
