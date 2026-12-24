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
    from datadog_api_client.v1_20270101.model.sunburst_legend import SunburstLegend
    from datadog_api_client.v1_20270101.model.sunburst_backend_request import SunburstBackendRequest
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.sunburst_widget_definition_type import SunburstWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.sunburst_legend_automatic import SunburstLegendAutomatic
    from datadog_api_client.v1_20270101.model.sunburst_known_legend import SunburstKnownLegend
    from datadog_api_client.v1_20270101.model.treemap_backend_request_formula import TreemapBackendRequestFormula
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class SunburstWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.sunburst_legend import SunburstLegend
        from datadog_api_client.v1_20270101.model.sunburst_backend_request import SunburstBackendRequest
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.sunburst_widget_definition_type import SunburstWidgetDefinitionType

        return {
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "hide_total": (bool,),
            "legend": (SunburstLegend,),
            "notes": (str,),
            "requests": ([SunburstBackendRequest],),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (SunburstWidgetDefinitionType,),
        }

    attribute_map = {
        "custom_links": "custom_links",
        "description": "description",
        "hide_total": "hide_total",
        "legend": "legend",
        "notes": "notes",
        "requests": "requests",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
    }

    def __init__(
        self_,
        requests: List[Union[SunburstBackendRequest, TreemapBackendRequestFormula]],
        type: SunburstWidgetDefinitionType,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        hide_total: Union[bool, UnsetType] = unset,
        legend: Union[SunburstLegend, SunburstLegendAutomatic, SunburstKnownLegend, UnsetType] = unset,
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
        Sunbursts are spot on to highlight how groups contribute to the total of a query.

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param hide_total: Hide total.
        :type hide_total: bool, optional

        :param legend: Sunburst Legend.
        :type legend: SunburstLegend, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: List of widget requests.
        :type requests: [SunburstBackendRequest]

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: SunburstWidgetDefinitionType
        """
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
        if hide_total is not unset:
            kwargs["hide_total"] = hide_total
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
        self_.type = type
