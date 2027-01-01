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
    from datadog_api_client.v1_20270101.model.formsizes import FORMSIZES
    from datadog_api_client.v1_20270101.model.split_graph_widget_definition_source_widget_definition import (
        SplitGraphWidgetDefinitionSourceWidgetDefinition,
    )
    from datadog_api_client.v1_20270101.model.split_config import SplitConfig
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.split_graph_widget_definition_type import SplitGraphWidgetDefinitionType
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
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class SplitGraphWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.formsizes import FORMSIZES
        from datadog_api_client.v1_20270101.model.split_graph_widget_definition_source_widget_definition import (
            SplitGraphWidgetDefinitionSourceWidgetDefinition,
        )
        from datadog_api_client.v1_20270101.model.split_config import SplitConfig
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.split_graph_widget_definition_type import (
            SplitGraphWidgetDefinitionType,
        )

        return {
            "description": (str,),
            "has_uniform_y_axes": (bool,),
            "notes": (str,),
            "size": (FORMSIZES,),
            "source_widget_definition": (SplitGraphWidgetDefinitionSourceWidgetDefinition,),
            "split_config": (SplitConfig,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (SplitGraphWidgetDefinitionType,),
        }

    attribute_map = {
        "description": "description",
        "has_uniform_y_axes": "has_uniform_y_axes",
        "notes": "notes",
        "size": "size",
        "source_widget_definition": "source_widget_definition",
        "split_config": "split_config",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
    }

    def __init__(
        self_,
        size: FORMSIZES,
        source_widget_definition: Union[
            SplitGraphWidgetDefinitionSourceWidgetDefinition,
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
        split_config: SplitConfig,
        type: SplitGraphWidgetDefinitionType,
        description: Union[str, UnsetType] = unset,
        has_uniform_y_axes: Union[bool, UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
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
        **kwargs,
    ):
        """
        The split graph widget allows you to create repeating units of a graph - one for each value in a group (for example: one per service)

        :param description: The description of the widget.
        :type description: str, optional

        :param has_uniform_y_axes: Has uniform y axes.
        :type has_uniform_y_axes: bool, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param size: FORMSIZES.
        :type size: FORMSIZES

        :param source_widget_definition: Definition of the widget to split across multiple graphs.
        :type source_widget_definition: SplitGraphWidgetDefinitionSourceWidgetDefinition

        :param split_config: Split Config.
        :type split_config: SplitConfig

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: SplitGraphWidgetDefinitionType
        """
        if description is not unset:
            kwargs["description"] = description
        if has_uniform_y_axes is not unset:
            kwargs["has_uniform_y_axes"] = has_uniform_y_axes
        if notes is not unset:
            kwargs["notes"] = notes
        if time is not unset:
            kwargs["time"] = time
        if title is not unset:
            kwargs["title"] = title
        if title_align is not unset:
            kwargs["title_align"] = title_align
        if title_size is not unset:
            kwargs["title_size"] = title_size
        super().__init__(kwargs)

        self_.size = size
        self_.source_widget_definition = source_widget_definition
        self_.split_config = split_config
        self_.type = type
