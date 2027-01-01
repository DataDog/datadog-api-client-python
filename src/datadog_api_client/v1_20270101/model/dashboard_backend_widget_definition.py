# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class DashboardBackendWidgetDefinition(ModelComposed):
    def __init__(self, **kwargs):
        """
        Definition of a dashboard widget.

        :param alert_id: Alert id.
        :type alert_id: str

        :param description: The description of the widget.
        :type description: str, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: AlertGraphWidgetDefinitionType

        :param viz_type: Alert Graph Viz Type.
        :type viz_type: AlertGraphVizType

        :param precision: Number of decimal to show. If not defined, will use the raw value.
        :type precision: float, optional

        :param text_align: Widget Text Align.
        :type text_align: WidgetTextAlign, optional

        :param text_size: Text size.
        :type text_size: str, optional

        :param unit: Unit.
        :type unit: str, optional

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param requests: List of widget requests.
        :type requests: [BarChartBackendRequest]

        :param style: Visual style configuration for bar chart and toplist widgets.
        :type style: WidgetDisplayStyle, optional

        :param check: Check.
        :type check: str

        :param group: Group reporting a single check.
        :type group: str, optional

        :param group_by: List of tag prefixes to group by in the case of a cluster check.
        :type group_by: [str], optional

        :param grouping: Check Status Widget Definition Grouping.
        :type grouping: CheckStatusWidgetDefinitionGrouping

        :param tags: List of tags used to filter the groups reporting a cluster check.
        :type tags: [str], optional

        :param legend_columns: Legend Columns.
        :type legend_columns: [TimeseriesWidgetLegendColumn], optional

        :param legend_layout: Layout of the widget legend.
        :type legend_layout: WidgetLegendLayout, optional

        :param legend_size: (Deprecated) The widget legend was replaced by a tooltip and sidebar.
        :type legend_size: str, optional

        :param markers: Backend Markers Array.
        :type markers: [WidgetMarker], optional

        :param show_legend: (Deprecated) The widget legend was replaced by a tooltip and sidebar.
        :type show_legend: bool, optional

        :param xaxis: Axis configuration for the x-axis of a distribution widget
            Since a distribution widget x-axis shows a scale of values, the options are slightly different than normal y-axes
        :type xaxis: DistributionXAxis, optional

        :param yaxis: Backend Distribution YAxis.
        :type yaxis: BackendDistributionYAxis, optional

        :param event_size: Size to use to display an event.
        :type event_size: WidgetEventSize, optional

        :param query: Query.
        :type query: str

        :param tags_execution: Used in legacy event management queries (legacy datadog events product).
            Controls whether search is based on AND or OR
        :type tags_execution: TagsExecution, optional

        :param color: Color.
        :type color: str, optional

        :param font_size: Font size.
        :type font_size: str, optional

        :param text: Text.
        :type text: str

        :param grouped_display: Defines how group-by are displayed in the funnel with a steps viz
            - stacked: the group-by are displayed on a single bar on top of each other
            - side_by_side: the group-by are displayed as a side-by-side bar chart for each step
        :type grouped_display: FunnelGroupByDisplay, optional

        :param view: Geomap View.
        :type view: GeomapView

        :param background_color: Background color.
        :type background_color: str, optional

        :param banner_img: Banner img.
        :type banner_img: str, optional

        :param default_state: Group Widget Definition Default State.
        :type default_state: GroupWidgetDefinitionDefaultState, optional

        :param layout_type: Layout Type.
        :type layout_type: LayoutType

        :param show_title: Whether to display the title.
        :type show_title: bool, optional

        :param widgets: List of widgets to display in the group.
        :type widgets: [DashboardBackendWidget]

        :param label_column: Heatgrid Label Column Config.
        :type label_column: HeatgridLabelColumnConfig, optional

        :param legend: Heatgrid Legend Config.
        :type legend: HeatgridLegendConfig, optional

        :param sort: Heatgrid Sort And Order By.
        :type sort: HeatgridSortAndOrderBy

        :param events: List of widget events. Deprecated - Use `overlay` request type instead.
        :type events: [LegacyEventOverlayQuery], optional

        :param no_group_hosts: Deprecated - Only used by the legacy metric-based format. Use `no_group_hosts` inside `requests` instead.
        :type no_group_hosts: bool, optional

        :param no_metric_hosts: Deprecated - Only used by the legacy metric-based format. Use `no_metric_hosts` inside `requests` instead.
        :type no_metric_hosts: bool, optional

        :param node_type: Deprecated - Only used by the legacy metric-based format. Use `node_type` inside `requests` instead.
        :type node_type: HostMapWidgetDefinitionNodeType, optional

        :param scope: Deprecated - Only used by the legacy metric-based format. Use `filter` inside `requests` instead.
        :type scope: [str], optional

        :param url: Url.
        :type url: str

        :param caption: Caption.
        :type caption: str, optional

        :param has_background: Has background.
        :type has_background: bool, optional

        :param has_border: Has border.
        :type has_border: bool, optional

        :param horizontal_align: Widget Text Align.
        :type horizontal_align: WidgetTextAlign, optional

        :param margin: Image Margin.
        :type margin: ImageMargin, optional

        :param sizing: How to size the image in the widget, mapped to CSS `object-fit`: `fill`, `contain` (default), `cover`, `none`, or `scale-down`. Legacy aliases `zoom`, `fit`, and `center` are also accepted; numeric values are accepted for legacy compatibility but have no effect.
        :type sizing: ImageWidgetDefinitionSizing, optional

        :param url_dark_theme: Url dark theme.
        :type url_dark_theme: str, optional

        :param vertical_align: How to align the widget content vertically.
        :type vertical_align: WidgetVerticalAlign, optional

        :param has_search_bar: Has Search Bar.
        :type has_search_bar: HasSearchBar, optional

        :param columns: Columns to display.
        :type columns: [str], optional

        :param cross_org_uuids: Source organization UUIDs for cross-organization queries.
        :type cross_org_uuids: [str], optional

        :param indexes: An array of index names to query in the stream. Use [] to query all indexes at once.
        :type indexes: [str], optional

        :param message_display: Message Display.
        :type message_display: MessageDisplay, optional

        :param show_date_column: Show date column.
        :type show_date_column: bool, optional

        :param show_message_column: Show message column.
        :type show_message_column: bool, optional

        :param storage: Storage Type.
        :type storage: StorageType, optional

        :param color_preference: Monitor Summary Widget Definition Color Preference.
        :type color_preference: MonitorSummaryWidgetDefinitionColorPreference, optional

        :param count: Count.
        :type count: float, optional

        :param display_format: Monitor Summary Widget Definition Display Format.
        :type display_format: MonitorSummaryWidgetDefinitionDisplayFormat, optional

        :param hide_zero_counts: Hide zero counts.
        :type hide_zero_counts: bool, optional

        :param last_triggered_format: Monitor Summary Widget Definition Last Triggered Format.
        :type last_triggered_format: MonitorSummaryWidgetDefinitionLastTriggeredFormat, optional

        :param show_investigation: Show investigation.
        :type show_investigation: bool, optional

        :param show_last_triggered: Show last triggered.
        :type show_last_triggered: bool, optional

        :param show_priority: Show priority.
        :type show_priority: bool, optional

        :param show_status: Show status.
        :type show_status: bool, optional

        :param show_sub_groups: Show sub groups.
        :type show_sub_groups: bool, optional

        :param start: The start of the list. Typically 0.
        :type start: float, optional

        :param summary_type: Monitor Summary Widget Definition Summary Type.
        :type summary_type: MonitorSummaryWidgetDefinitionSummaryType, optional

        :param content: Content.
        :type content: str

        :param has_padding: Has padding.
        :type has_padding: bool, optional

        :param show_tick: Show tick.
        :type show_tick: bool, optional

        :param tick_edge: Note Widget Definition Tick Edge.
        :type tick_edge: NoteWidgetDefinitionTickEdge, optional

        :param tick_pos: Tick pos.
        :type tick_pos: str, optional

        :param powerpack_id: UUID of the associated powerpack.
        :type powerpack_id: str

        :param state: Powerpack State.
        :type state: PowerpackState, optional

        :param template_variables: Powerpack Backend Template Variables.
        :type template_variables: PowerpackBackendTemplateVariables, optional

        :param auto_horizontal_scrolling: Auto horizontal scrolling.
        :type auto_horizontal_scrolling: bool, optional

        :param num_sticky_columns: Num sticky columns.
        :type num_sticky_columns: float, optional

        :param autoscale: Autoscale.
        :type autoscale: bool, optional

        :param custom_unit: Custom unit.
        :type custom_unit: str, optional

        :param timeseries_background: Timeseries Background.
        :type timeseries_background: TimeseriesBackground, optional

        :param inputs: Array of workflow inputs to map to dashboard template variables.
        :type inputs: [RunWorkflowExecutionInput], optional

        :param workflow_id: Workflow id.
        :type workflow_id: str

        :param show_other_links: Show other links.
        :type show_other_links: bool, optional

        :param sort_nodes: Sort nodes.
        :type sort_nodes: bool, optional

        :param color_by_groups: Color by groups.
        :type color_by_groups: [str], optional

        :param palette: Color palette to apply to the widget. Supported values include `datadog16`, `datadog32`, `semantic`, `classic`, and `dog_classic`. A guide to the available color palettes can be found at https://docs.datadoghq.com/dashboards/guide/widget_colors
        :type palette: str, optional

        :param filters: Your environment and primary tag (or * if enabled for your account).
        :type filters: [str]

        :param service: APM service name.
        :type service: str

        :param additional_query_filters: Additional query filters.
        :type additional_query_filters: str, optional

        :param global_time_target: Global time target.
        :type global_time_target: str, optional

        :param show_error_budget: Show error budget.
        :type show_error_budget: bool

        :param slo_id: Slo id.
        :type slo_id: str, none_type

        :param time_windows: Time windows.
        :type time_windows: [SloWidgetTimeWindow]

        :param view_mode: Slo Widget View Mode.
        :type view_mode: SloWidgetViewMode

        :param view_type: SLOWidget Definition View Type.
        :type view_type: SLOWidgetDefinitionViewType

        :param has_uniform_y_axes: Has uniform y axes.
        :type has_uniform_y_axes: bool, optional

        :param size: FORMSIZES.
        :type size: FORMSIZES

        :param source_widget_definition: Definition of the widget to split across multiple graphs.
        :type source_widget_definition: SplitGraphWidgetDefinitionSourceWidgetDefinition

        :param split_config: Split Config.
        :type split_config: SplitConfig

        :param hide_total: Hide total.
        :type hide_total: bool, optional

        :param anomaly_detection: Anomaly Detection Config.
        :type anomaly_detection: AnomalyDetectionConfig, optional

        :param right_yaxis: Backend Timeseries Axis Definition.
        :type right_yaxis: BackendTimeseriesAxisDefinition, optional

        :param data: Custom Topology Map Inline Data.
        :type data: CustomTopologyMapInlineData, optional

        :param layout: Algorithm for positioning nodes and edges.
        :type layout: CustomTopologyMapLayout, optional

        :param env: Environment name.
        :type env: str

        :param show_breakdown: Show breakdown.
        :type show_breakdown: bool, optional

        :param show_distribution: Show distribution.
        :type show_distribution: bool, optional

        :param show_errors: Show errors.
        :type show_errors: bool, optional

        :param show_hits: Show hits.
        :type show_hits: bool, optional

        :param show_latency: Show latency.
        :type show_latency: bool, optional

        :param show_resource_list: Show resource list.
        :type show_resource_list: bool, optional

        :param size_format: Service Summary Size.
        :type size_format: ServiceSummarySize, optional

        :param span_name: Span name.
        :type span_name: str

        :param color_by: Tree Map Widget Definition Color By.
        :type color_by: TreeMapWidgetDefinitionColorBy, optional

        :param size_by: Tree Map Widget Definition Size By.
        :type size_by: TreeMapWidgetDefinitionSizeBy, optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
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
        from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition import (
            MonitorSummaryWidgetDefinition,
        )
        from datadog_api_client.v1_20270101.model.note_widget_definition import NoteWidgetDefinition
        from datadog_api_client.v1_20270101.model.point_plot_widget_definition import PointPlotWidgetDefinition
        from datadog_api_client.v1_20270101.model.powerpack_widget_definition import PowerpackWidgetDefinition
        from datadog_api_client.v1_20270101.model.table_widget_definition import TableWidgetDefinition
        from datadog_api_client.v1_20270101.model.query_value_widget_definition import QueryValueWidgetDefinition
        from datadog_api_client.v1_20270101.model.retention_curve_widget_definition import (
            RetentionCurveWidgetDefinition,
        )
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
        from datadog_api_client.v1_20270101.model.service_summary_widget_definition import (
            ServiceSummaryWidgetDefinition,
        )
        from datadog_api_client.v1_20270101.model.tree_map_widget_definition import TreeMapWidgetDefinition

        return {
            "oneOf": [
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
        }
