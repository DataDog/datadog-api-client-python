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
    from datadog_api_client.v1_20270101.model.timeseries_widget_legend_column import TimeseriesWidgetLegendColumn
    from datadog_api_client.v1_20270101.model.widget_legend_layout import WidgetLegendLayout
    from datadog_api_client.v1_20270101.model.widget_marker import WidgetMarker
    from datadog_api_client.v1_20270101.model.distribution_backend_request import DistributionBackendRequest
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.distribution_widget_definition_type import (
        DistributionWidgetDefinitionType,
    )
    from datadog_api_client.v1_20270101.model.distribution_x_axis import DistributionXAxis
    from datadog_api_client.v1_20270101.model.backend_distribution_y_axis import BackendDistributionYAxis
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.distribution_backend_request_formula import (
        DistributionBackendRequestFormula,
    )
    from datadog_api_client.v1_20270101.model.styled_metric_request import StyledMetricRequest
    from datadog_api_client.v1_20270101.model.distribution_backend_request_log_query import (
        DistributionBackendRequestLogQuery,
    )
    from datadog_api_client.v1_20270101.model.distribution_backend_request_apm_query import (
        DistributionBackendRequestApmQuery,
    )
    from datadog_api_client.v1_20270101.model.distribution_backend_request_network_query import (
        DistributionBackendRequestNetworkQuery,
    )
    from datadog_api_client.v1_20270101.model.distribution_backend_request_rum_query import (
        DistributionBackendRequestRumQuery,
    )
    from datadog_api_client.v1_20270101.model.distribution_backend_request_security_query import (
        DistributionBackendRequestSecurityQuery,
    )
    from datadog_api_client.v1_20270101.model.distribution_backend_request_event_query import (
        DistributionBackendRequestEventQuery,
    )
    from datadog_api_client.v1_20270101.model.distribution_backend_request_profile_metrics_query import (
        DistributionBackendRequestProfileMetricsQuery,
    )
    from datadog_api_client.v1_20270101.model.distribution_backend_request_audit_query import (
        DistributionBackendRequestAuditQuery,
    )
    from datadog_api_client.v1_20270101.model.distribution_backend_request_apm_stats_query import (
        DistributionBackendRequestApmStatsQuery,
    )
    from datadog_api_client.v1_20270101.model.styled_process_request import StyledProcessRequest
    from datadog_api_client.v1_20270101.model.styled_metrics_histogram_request import StyledMetricsHistogramRequest
    from datadog_api_client.v1_20270101.model.distribution_backend_request_histogram import (
        DistributionBackendRequestHistogram,
    )
    from datadog_api_client.v1_20270101.model.distribution_backend_request_histogram2 import (
        DistributionBackendRequestHistogram2,
    )
    from datadog_api_client.v1_20270101.model.distribution_backend_request_histogram3 import (
        DistributionBackendRequestHistogram3,
    )
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class DistributionWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.timeseries_widget_legend_column import TimeseriesWidgetLegendColumn
        from datadog_api_client.v1_20270101.model.widget_legend_layout import WidgetLegendLayout
        from datadog_api_client.v1_20270101.model.widget_marker import WidgetMarker
        from datadog_api_client.v1_20270101.model.distribution_backend_request import DistributionBackendRequest
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.distribution_widget_definition_type import (
            DistributionWidgetDefinitionType,
        )
        from datadog_api_client.v1_20270101.model.distribution_x_axis import DistributionXAxis
        from datadog_api_client.v1_20270101.model.backend_distribution_y_axis import BackendDistributionYAxis

        return {
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "legend_columns": ([TimeseriesWidgetLegendColumn],),
            "legend_layout": (WidgetLegendLayout,),
            "legend_size": (str,),
            "markers": ([WidgetMarker],),
            "notes": (str,),
            "requests": ([DistributionBackendRequest],),
            "show_legend": (bool,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (DistributionWidgetDefinitionType,),
            "xaxis": (DistributionXAxis,),
            "yaxis": (BackendDistributionYAxis,),
        }

    attribute_map = {
        "custom_links": "custom_links",
        "description": "description",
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
                DistributionBackendRequest,
                DistributionBackendRequestFormula,
                StyledMetricRequest,
                DistributionBackendRequestLogQuery,
                DistributionBackendRequestApmQuery,
                DistributionBackendRequestNetworkQuery,
                DistributionBackendRequestRumQuery,
                DistributionBackendRequestSecurityQuery,
                DistributionBackendRequestEventQuery,
                DistributionBackendRequestProfileMetricsQuery,
                DistributionBackendRequestAuditQuery,
                DistributionBackendRequestApmStatsQuery,
                StyledProcessRequest,
                StyledMetricsHistogramRequest,
                DistributionBackendRequestHistogram,
                DistributionBackendRequestHistogram2,
                DistributionBackendRequestHistogram3,
            ]
        ],
        type: DistributionWidgetDefinitionType,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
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
        xaxis: Union[DistributionXAxis, UnsetType] = unset,
        yaxis: Union[BackendDistributionYAxis, UnsetType] = unset,
        **kwargs,
    ):
        """
        The Distribution visualization is another way of showing metrics
        aggregated across one or several tags, such as hosts.
        Unlike the heat map, a distribution graph’s x-axis is quantity rather than time.

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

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
        :type requests: [DistributionBackendRequest]

        :param show_legend: (Deprecated) The widget legend was replaced by a tooltip and sidebar.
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
        :type type: DistributionWidgetDefinitionType

        :param xaxis: Axis configuration for the x-axis of a distribution widget
            Since a distribution widget x-axis shows a scale of values, the options are slightly different than normal y-axes
        :type xaxis: DistributionXAxis, optional

        :param yaxis: Backend Distribution YAxis.
        :type yaxis: BackendDistributionYAxis, optional
        """
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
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
