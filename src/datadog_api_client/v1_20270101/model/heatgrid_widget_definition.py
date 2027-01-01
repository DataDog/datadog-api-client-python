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
    from datadog_api_client.v1_20270101.model.heatgrid_color_config import HeatgridColorConfig
    from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
    from datadog_api_client.v1_20270101.model.heatgrid_label_column_config import HeatgridLabelColumnConfig
    from datadog_api_client.v1_20270101.model.heatgrid_legend_config import HeatgridLegendConfig
    from datadog_api_client.v1_20270101.model.timeseries_formula_request import TimeseriesFormulaRequest
    from datadog_api_client.v1_20270101.model.heatgrid_sort_and_order_by import HeatgridSortAndOrderBy
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.heatgrid_widget_definition_type import HeatgridWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.heatgrid_gradient_config import HeatgridGradientConfig
    from datadog_api_client.v1_20270101.model.heatgrid_discrete_config import HeatgridDiscreteConfig
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class HeatgridWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.heatgrid_color_config import HeatgridColorConfig
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.heatgrid_label_column_config import HeatgridLabelColumnConfig
        from datadog_api_client.v1_20270101.model.heatgrid_legend_config import HeatgridLegendConfig
        from datadog_api_client.v1_20270101.model.timeseries_formula_request import TimeseriesFormulaRequest
        from datadog_api_client.v1_20270101.model.heatgrid_sort_and_order_by import HeatgridSortAndOrderBy
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.heatgrid_widget_definition_type import HeatgridWidgetDefinitionType

        return {
            "color": (HeatgridColorConfig,),
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "label_column": (HeatgridLabelColumnConfig,),
            "legend": (HeatgridLegendConfig,),
            "notes": (str,),
            "requests": ([TimeseriesFormulaRequest],),
            "sort": (HeatgridSortAndOrderBy,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (HeatgridWidgetDefinitionType,),
        }

    attribute_map = {
        "color": "color",
        "custom_links": "custom_links",
        "description": "description",
        "label_column": "label_column",
        "legend": "legend",
        "notes": "notes",
        "requests": "requests",
        "sort": "sort",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
    }

    def __init__(
        self_,
        requests: List[TimeseriesFormulaRequest],
        sort: HeatgridSortAndOrderBy,
        type: HeatgridWidgetDefinitionType,
        color: Union[HeatgridColorConfig, HeatgridGradientConfig, HeatgridDiscreteConfig, UnsetType] = unset,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        label_column: Union[HeatgridLabelColumnConfig, UnsetType] = unset,
        legend: Union[HeatgridLegendConfig, UnsetType] = unset,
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
        The heatgrid visualization displays values for each group over time using color.

        :param color: Heatgrid Color Config.
        :type color: HeatgridColorConfig, optional

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param label_column: Heatgrid Label Column Config.
        :type label_column: HeatgridLabelColumnConfig, optional

        :param legend: Heatgrid Legend Config.
        :type legend: HeatgridLegendConfig, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: Widget requests. The widget displays one formula, which can combine multiple queries.
        :type requests: [TimeseriesFormulaRequest]

        :param sort: Heatgrid Sort And Order By.
        :type sort: HeatgridSortAndOrderBy

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: HeatgridWidgetDefinitionType
        """
        if color is not unset:
            kwargs["color"] = color
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
        if label_column is not unset:
            kwargs["label_column"] = label_column
        if legend is not unset:
            kwargs["legend"] = legend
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

        self_.requests = requests
        self_.sort = sort
        self_.type = type
