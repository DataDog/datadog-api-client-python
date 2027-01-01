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
    from datadog_api_client.v1_20270101.model.dashboard_backend_widget_definition import (
        DashboardBackendWidgetDefinition,
    )
    from datadog_api_client.v1_20270101.model.widget_layout import WidgetLayout
    from datadog_api_client.v1_20270101.model.alert_graph_widget_definition import AlertGraphWidgetDefinition
    from datadog_api_client.v1_20270101.model.alert_value_widget_definition import AlertValueWidgetDefinition
    from datadog_api_client.v1_20270101.model.bar_chart_widget_definition import BarChartWidgetDefinition
    from datadog_api_client.v1_20270101.model.change_widget_definition import ChangeWidgetDefinition
    from datadog_api_client.v1_20270101.model.check_status_widget_definition import CheckStatusWidgetDefinition
    from datadog_api_client.v1_20270101.model.cohort_widget_definition import CohortWidgetDefinition
    from datadog_api_client.v1_20270101.model.distribution_widget_definition import DistributionWidgetDefinition
    from datadog_api_client.v1_20270101.model.embedded_app_widget_definition import EmbeddedAppWidgetDefinition
    from datadog_api_client.v1_20270101.model.event_stream_widget_definition import EventStreamWidgetDefinition
    from datadog_api_client.v1_20270101.model.event_timeline_widget_definition import EventTimelineWidgetDefinition
    from datadog_api_client.v1_20270101.model.free_text_widget_definition import FreeTextWidgetDefinition
    from datadog_api_client.v1_20270101.model.funnel_widget_definition import FunnelWidgetDefinition
    from datadog_api_client.v1_20270101.model.geomap_widget_definition import GeomapWidgetDefinition
    from datadog_api_client.v1_20270101.model.group_widget_definition import GroupWidgetDefinition
    from datadog_api_client.v1_20270101.model.heatgrid_widget_definition import HeatgridWidgetDefinition
    from datadog_api_client.v1_20270101.model.heat_map_widget_definition import HeatMapWidgetDefinition
    from datadog_api_client.v1_20270101.model.host_map_widget_definition import HostMapWidgetDefinition
    from datadog_api_client.v1_20270101.model.i_frame_widget_definition import IFrameWidgetDefinition
    from datadog_api_client.v1_20270101.model.image_widget_definition import ImageWidgetDefinition
    from datadog_api_client.v1_20270101.model.journey_map_widget_definition import JourneyMapWidgetDefinition
    from datadog_api_client.v1_20270101.model.list_stream_widget_definition import ListStreamWidgetDefinition
    from datadog_api_client.v1_20270101.model.log_stream_widget_definition import LogStreamWidgetDefinition
    from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition import MonitorSummaryWidgetDefinition
    from datadog_api_client.v1_20270101.model.note_widget_definition import NoteWidgetDefinition
    from datadog_api_client.v1_20270101.model.point_plot_widget_definition import PointPlotWidgetDefinition
    from datadog_api_client.v1_20270101.model.powerpack_widget_definition import PowerpackWidgetDefinition
    from datadog_api_client.v1_20270101.model.table_widget_definition import TableWidgetDefinition
    from datadog_api_client.v1_20270101.model.query_value_widget_definition import QueryValueWidgetDefinition
    from datadog_api_client.v1_20270101.model.retention_curve_widget_definition import RetentionCurveWidgetDefinition
    from datadog_api_client.v1_20270101.model.run_workflow_widget_definition import RunWorkflowWidgetDefinition
    from datadog_api_client.v1_20270101.model.sankey_widget_definition import SankeyWidgetDefinition
    from datadog_api_client.v1_20270101.model.scatter_plot_widget_definition import ScatterPlotWidgetDefinition
    from datadog_api_client.v1_20270101.model.service_map_widget_definition import ServiceMapWidgetDefinition
    from datadog_api_client.v1_20270101.model.slo_widget_definition import SLOWidgetDefinition
    from datadog_api_client.v1_20270101.model.slo_list_widget_definition import SLOListWidgetDefinition
    from datadog_api_client.v1_20270101.model.split_graph_widget_definition import SplitGraphWidgetDefinition
    from datadog_api_client.v1_20270101.model.sunburst_widget_definition import SunburstWidgetDefinition
    from datadog_api_client.v1_20270101.model.timeseries_widget_definition import TimeseriesWidgetDefinition
    from datadog_api_client.v1_20270101.model.toplist_widget_definition import ToplistWidgetDefinition
    from datadog_api_client.v1_20270101.model.topology_map_widget_definition import TopologyMapWidgetDefinition
    from datadog_api_client.v1_20270101.model.service_summary_widget_definition import ServiceSummaryWidgetDefinition
    from datadog_api_client.v1_20270101.model.tree_map_widget_definition import TreeMapWidgetDefinition


class StandardDashboardBackendWidget(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.dashboard_backend_widget_definition import (
            DashboardBackendWidgetDefinition,
        )
        from datadog_api_client.v1_20270101.model.widget_layout import WidgetLayout

        return {
            "definition": (DashboardBackendWidgetDefinition,),
            "id": (float,),
            "layout": (WidgetLayout,),
        }

    attribute_map = {
        "definition": "definition",
        "id": "id",
        "layout": "layout",
    }

    def __init__(
        self_,
        definition: Union[
            DashboardBackendWidgetDefinition,
            AlertGraphWidgetDefinition,
            AlertValueWidgetDefinition,
            BarChartWidgetDefinition,
            ChangeWidgetDefinition,
            CheckStatusWidgetDefinition,
            CohortWidgetDefinition,
            DistributionWidgetDefinition,
            EmbeddedAppWidgetDefinition,
            EventStreamWidgetDefinition,
            EventTimelineWidgetDefinition,
            FreeTextWidgetDefinition,
            FunnelWidgetDefinition,
            GeomapWidgetDefinition,
            GroupWidgetDefinition,
            HeatgridWidgetDefinition,
            HeatMapWidgetDefinition,
            HostMapWidgetDefinition,
            IFrameWidgetDefinition,
            ImageWidgetDefinition,
            JourneyMapWidgetDefinition,
            ListStreamWidgetDefinition,
            LogStreamWidgetDefinition,
            MonitorSummaryWidgetDefinition,
            NoteWidgetDefinition,
            PointPlotWidgetDefinition,
            PowerpackWidgetDefinition,
            TableWidgetDefinition,
            QueryValueWidgetDefinition,
            RetentionCurveWidgetDefinition,
            RunWorkflowWidgetDefinition,
            SankeyWidgetDefinition,
            ScatterPlotWidgetDefinition,
            ServiceMapWidgetDefinition,
            SLOWidgetDefinition,
            SLOListWidgetDefinition,
            SplitGraphWidgetDefinition,
            SunburstWidgetDefinition,
            TimeseriesWidgetDefinition,
            ToplistWidgetDefinition,
            TopologyMapWidgetDefinition,
            ServiceSummaryWidgetDefinition,
            TreeMapWidgetDefinition,
        ],
        id: Union[float, UnsetType] = unset,
        layout: Union[WidgetLayout, UnsetType] = unset,
        **kwargs,
    ):
        """
        Standard dashboard widget wrapper containing a widget definition, ID, and layout.

        :param definition: Definition of a dashboard widget.
        :type definition: DashboardBackendWidgetDefinition

        :param id: ID of the widget.
        :type id: float, optional

        :param layout: The layout for a widget on a ``free`` or **new dashboard layout** dashboard.
        :type layout: WidgetLayout, optional
        """
        if id is not unset:
            kwargs["id"] = id
        if layout is not unset:
            kwargs["layout"] = layout
        super().__init__(kwargs)

        self_.definition = definition
