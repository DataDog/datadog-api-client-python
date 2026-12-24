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
    from datadog_api_client.v1_20270101.model.scatter_plot_legend_type import ScatterPlotLegendType
    from datadog_api_client.v1_20270101.model.marker import Marker
    from datadog_api_client.v1_20270101.model.point_plot_data_projection_request import PointPlotDataProjectionRequest
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.point_plot_widget_definition_type import PointPlotWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.axis import Axis
    from datadog_api_client.v1_20270101.model.scatter_plot_legend_type_automatic import ScatterPlotLegendTypeAutomatic
    from datadog_api_client.v1_20270101.model.sunburst_known_legend_none import SunburstKnownLegendNone
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class PointPlotWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.scatter_plot_legend_type import ScatterPlotLegendType
        from datadog_api_client.v1_20270101.model.marker import Marker
        from datadog_api_client.v1_20270101.model.point_plot_data_projection_request import (
            PointPlotDataProjectionRequest,
        )
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.point_plot_widget_definition_type import PointPlotWidgetDefinitionType
        from datadog_api_client.v1_20270101.model.axis import Axis

        return {
            "description": (str,),
            "legend": (ScatterPlotLegendType,),
            "markers": ([Marker],),
            "notes": (str,),
            "requests": ([PointPlotDataProjectionRequest],),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (PointPlotWidgetDefinitionType,),
            "yaxis": (Axis,),
        }

    attribute_map = {
        "description": "description",
        "legend": "legend",
        "markers": "markers",
        "notes": "notes",
        "requests": "requests",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
        "yaxis": "yaxis",
    }

    def __init__(
        self_,
        requests: List[PointPlotDataProjectionRequest],
        type: PointPlotWidgetDefinitionType,
        description: Union[str, UnsetType] = unset,
        legend: Union[
            ScatterPlotLegendType, ScatterPlotLegendTypeAutomatic, SunburstKnownLegendNone, UnsetType
        ] = unset,
        markers: Union[List[Marker], UnsetType] = unset,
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
        yaxis: Union[Axis, UnsetType] = unset,
        **kwargs,
    ):
        """
        The point plot displays individual data points over time.

        :param description: The description of the widget.
        :type description: str, optional

        :param legend: Scatter Plot Legend Type.
        :type legend: ScatterPlotLegendType, optional

        :param markers: List of markers.
        :type markers: [Marker], optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: List of widget requests.
        :type requests: [PointPlotDataProjectionRequest]

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: PointPlotWidgetDefinitionType

        :param yaxis: Axis.
        :type yaxis: Axis, optional
        """
        if description is not unset:
            kwargs["description"] = description
        if legend is not unset:
            kwargs["legend"] = legend
        if markers is not unset:
            kwargs["markers"] = markers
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
        if yaxis is not unset:
            kwargs["yaxis"] = yaxis
        super().__init__(kwargs)

        self_.requests = requests
        self_.type = type
