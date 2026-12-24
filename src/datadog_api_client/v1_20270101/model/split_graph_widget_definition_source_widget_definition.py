# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class SplitGraphWidgetDefinitionSourceWidgetDefinition(ModelComposed):
    def __init__(self, **kwargs):
        """
        Definition of the widget to split across multiple graphs.

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: List of widget requests.
        :type requests: [BarChartBackendRequest]

        :param style: Visual style configuration for bar chart and toplist widgets.
        :type style: WidgetDisplayStyle, optional

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: BarChartWidgetDefinitionType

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

        :param view: Geomap View.
        :type view: GeomapView

        :param color: Heatgrid Color Config.
        :type color: HeatgridColorConfig, optional

        :param label_column: Heatgrid Label Column Config.
        :type label_column: HeatgridLabelColumnConfig, optional

        :param legend: Heatgrid Legend Config.
        :type legend: HeatgridLegendConfig, optional

        :param sort: Heatgrid Sort And Order By.
        :type sort: HeatgridSortAndOrderBy

        :param auto_horizontal_scrolling: Auto horizontal scrolling.
        :type auto_horizontal_scrolling: bool, optional

        :param has_search_bar: Has Search Bar.
        :type has_search_bar: HasSearchBar, optional

        :param num_sticky_columns: Num sticky columns.
        :type num_sticky_columns: float, optional

        :param autoscale: Autoscale.
        :type autoscale: bool, optional

        :param custom_unit: Custom unit.
        :type custom_unit: str, optional

        :param precision: Number of decimals to show. If not defined, the widget uses the raw value.
        :type precision: float, optional

        :param text_align: Widget Text Align.
        :type text_align: WidgetTextAlign, optional

        :param timeseries_background: Timeseries Background.
        :type timeseries_background: TimeseriesBackground, optional

        :param color_by_groups: Color by groups.
        :type color_by_groups: [str], optional

        :param palette: Color palette to apply to the widget. Supported values include `datadog16`, `datadog32`, `semantic`, `classic`, and `dog_classic`. A guide to the available color palettes can be found at https://docs.datadoghq.com/dashboards/guide/widget_colors
        :type palette: str, optional

        :param hide_total: Hide total.
        :type hide_total: bool, optional

        :param anomaly_detection: Anomaly Detection Config.
        :type anomaly_detection: AnomalyDetectionConfig, optional

        :param events: List of widget events. Deprecated - Use `overlay` request type instead.
        :type events: [LegacyEventOverlayQuery], optional

        :param right_yaxis: Backend Timeseries Axis Definition.
        :type right_yaxis: BackendTimeseriesAxisDefinition, optional

        :param color_by: Tree Map Widget Definition Color By.
        :type color_by: TreeMapWidgetDefinitionColorBy, optional

        :param group_by: Grouping for process-memory treemaps: `process`, `user`, or `family`.
        :type group_by: TreeMapWidgetDefinitionGroupBy, optional

        :param size_by: Tree Map Widget Definition Size By.
        :type size_by: TreeMapWidgetDefinitionSizeBy, optional

        :param specification: Wildcard Widget Definition Specification.
        :type specification: WildcardWidgetDefinitionSpecification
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
        from datadog_api_client.v1_20270101.model.bar_chart_widget_definition import BarChartWidgetDefinition
        from datadog_api_client.v1_20270101.model.change_widget_definition import ChangeWidgetDefinition
        from datadog_api_client.v1_20270101.model.distribution_widget_definition import DistributionWidgetDefinition
        from datadog_api_client.v1_20270101.model.geomap_widget_definition import GeomapWidgetDefinition
        from datadog_api_client.v1_20270101.model.heatgrid_widget_definition import HeatgridWidgetDefinition
        from datadog_api_client.v1_20270101.model.table_widget_definition import TableWidgetDefinition
        from datadog_api_client.v1_20270101.model.query_value_widget_definition import QueryValueWidgetDefinition
        from datadog_api_client.v1_20270101.model.scatter_plot_widget_definition import ScatterPlotWidgetDefinition
        from datadog_api_client.v1_20270101.model.sunburst_widget_definition import SunburstWidgetDefinition
        from datadog_api_client.v1_20270101.model.timeseries_widget_definition import TimeseriesWidgetDefinition
        from datadog_api_client.v1_20270101.model.toplist_widget_definition import ToplistWidgetDefinition
        from datadog_api_client.v1_20270101.model.tree_map_widget_definition import TreeMapWidgetDefinition
        from datadog_api_client.v1_20270101.model.wildcard_widget_definition import WildcardWidgetDefinition

        return {
            "oneOf": [
                BarChartWidgetDefinition,
                ChangeWidgetDefinition,
                DistributionWidgetDefinition,
                GeomapWidgetDefinition,
                HeatgridWidgetDefinition,
                TableWidgetDefinition,
                QueryValueWidgetDefinition,
                ScatterPlotWidgetDefinition,
                SunburstWidgetDefinition,
                TimeseriesWidgetDefinition,
                ToplistWidgetDefinition,
                TreeMapWidgetDefinition,
                WildcardWidgetDefinition,
            ],
        }
