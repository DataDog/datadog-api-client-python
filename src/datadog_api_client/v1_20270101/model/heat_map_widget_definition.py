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
    from datadog_api_client.v1_20270101.model.legacy_event_overlay_query import LegacyEventOverlayQuery
    from datadog_api_client.v1_20270101.model.timeseries_widget_legend_column import TimeseriesWidgetLegendColumn
    from datadog_api_client.v1_20270101.model.widget_legend_layout import WidgetLegendLayout
    from datadog_api_client.v1_20270101.model.widget_marker import WidgetMarker
    from datadog_api_client.v1_20270101.model.heatmap_backend_request import HeatmapBackendRequest
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.heat_map_widget_definition_type import HeatMapWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.heatmap_x_axis import HeatmapXAxis
    from datadog_api_client.v1_20270101.model.heat_map_widget_definition_yaxis import HeatMapWidgetDefinitionYaxis
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.styled_metric_request import StyledMetricRequest
    from datadog_api_client.v1_20270101.model.heatmap_backend_request_formula import HeatmapBackendRequestFormula
    from datadog_api_client.v1_20270101.model.styled_process_request import StyledProcessRequest
    from datadog_api_client.v1_20270101.model.styled_metrics_histogram_request import StyledMetricsHistogramRequest
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class HeatMapWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.legacy_event_overlay_query import LegacyEventOverlayQuery
        from datadog_api_client.v1_20270101.model.timeseries_widget_legend_column import TimeseriesWidgetLegendColumn
        from datadog_api_client.v1_20270101.model.widget_legend_layout import WidgetLegendLayout
        from datadog_api_client.v1_20270101.model.widget_marker import WidgetMarker
        from datadog_api_client.v1_20270101.model.heatmap_backend_request import HeatmapBackendRequest
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.heat_map_widget_definition_type import HeatMapWidgetDefinitionType
        from datadog_api_client.v1_20270101.model.heatmap_x_axis import HeatmapXAxis
        from datadog_api_client.v1_20270101.model.heat_map_widget_definition_yaxis import HeatMapWidgetDefinitionYaxis

        return {
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "events": ([LegacyEventOverlayQuery],),
            "legend_columns": ([TimeseriesWidgetLegendColumn],),
            "legend_layout": (WidgetLegendLayout,),
            "legend_size": (str,),
            "markers": ([WidgetMarker],),
            "notes": (str,),
            "requests": ([HeatmapBackendRequest],),
            "show_legend": (bool,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (HeatMapWidgetDefinitionType,),
            "xaxis": (HeatmapXAxis,),
            "yaxis": (HeatMapWidgetDefinitionYaxis,),
        }

    attribute_map = {
        "custom_links": "custom_links",
        "description": "description",
        "events": "events",
        "legend_columns": "legend_columns",
        "legend_layout": "legend_layout",
        "legend_size": "legend_size",
        "markers": "markers",
        "notes": "notes",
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
        requests: List[
            Union[
                HeatmapBackendRequest,
                StyledMetricRequest,
                HeatmapBackendRequestFormula,
                StyledProcessRequest,
                StyledMetricsHistogramRequest,
            ]
        ],
        type: HeatMapWidgetDefinitionType,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        events: Union[List[LegacyEventOverlayQuery], UnsetType] = unset,
        legend_columns: Union[List[TimeseriesWidgetLegendColumn], UnsetType] = unset,
        legend_layout: Union[WidgetLegendLayout, UnsetType] = unset,
        legend_size: Union[str, UnsetType] = unset,
        markers: Union[List[WidgetMarker], UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
        show_legend: Union[bool, UnsetType] = unset,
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
        xaxis: Union[HeatmapXAxis, UnsetType] = unset,
        yaxis: Union[HeatMapWidgetDefinitionYaxis, UnsetType] = unset,
        **kwargs,
    ):
        """
        The heat map visualization shows metrics aggregated across many tags, such as hosts. The more hosts that have a particular value, the darker that square is.

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param events: List of widget events. Deprecated - Use ``overlay`` request type instead.
        :type events: [LegacyEventOverlayQuery], optional

        :param legend_columns: Legend Columns.
        :type legend_columns: [TimeseriesWidgetLegendColumn], optional

        :param legend_layout: Layout of the widget legend.
        :type legend_layout: WidgetLegendLayout, optional

        :param legend_size: (Deprecated) The widget legend was replaced by a tooltip and sidebar.
        :type legend_size: str, optional

        :param markers: Backend Markers Array.
        :type markers: [WidgetMarker], optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: List of widget requests.
        :type requests: [HeatmapBackendRequest]

        :param show_legend: Whether to display the legend.
        :type show_legend: bool, optional

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: HeatMapWidgetDefinitionType

        :param xaxis: Heatmap XAxis.
        :type xaxis: HeatmapXAxis, optional

        :param yaxis: Y-axis controls for the widget.
        :type yaxis: HeatMapWidgetDefinitionYaxis, optional
        """
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
        if events is not unset:
            kwargs["events"] = events
        if legend_columns is not unset:
            kwargs["legend_columns"] = legend_columns
        if legend_layout is not unset:
            kwargs["legend_layout"] = legend_layout
        if legend_size is not unset:
            kwargs["legend_size"] = legend_size
        if markers is not unset:
            kwargs["markers"] = markers
        if notes is not unset:
            kwargs["notes"] = notes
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
