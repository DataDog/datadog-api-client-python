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
    from datadog_api_client.v1_20270101.model.geomap_backend_request import GeomapBackendRequest
    from datadog_api_client.v1_20270101.model.geomap_style import GeomapStyle
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.geomap_widget_definition_type import GeomapWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.geomap_view import GeomapView
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.geomap_backend_regions_request import GeomapBackendRegionsRequest
    from datadog_api_client.v1_20270101.model.geomap_backend_points_request import GeomapBackendPointsRequest
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5
    from datadog_api_client.v1_20270101.model.geomap_view_focus import GeomapViewFocus
    from datadog_api_client.v1_20270101.model.geomap_view_custom_extent import GeomapViewCustomExtent


class GeomapWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.geomap_backend_request import GeomapBackendRequest
        from datadog_api_client.v1_20270101.model.geomap_style import GeomapStyle
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.geomap_widget_definition_type import GeomapWidgetDefinitionType
        from datadog_api_client.v1_20270101.model.geomap_view import GeomapView

        return {
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "notes": (str,),
            "requests": ([GeomapBackendRequest],),
            "style": (GeomapStyle,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (GeomapWidgetDefinitionType,),
            "view": (GeomapView,),
        }

    attribute_map = {
        "custom_links": "custom_links",
        "description": "description",
        "notes": "notes",
        "requests": "requests",
        "style": "style",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
        "view": "view",
    }

    def __init__(
        self_,
        requests: List[Union[GeomapBackendRequest, GeomapBackendRegionsRequest, GeomapBackendPointsRequest]],
        style: GeomapStyle,
        type: GeomapWidgetDefinitionType,
        view: Union[GeomapView, GeomapViewFocus, GeomapViewCustomExtent],
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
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
        This visualization displays a series of values by country on a world map.

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: Array of request objects to display in the widget. May include an optional request for the region layer and/or an optional request for the points layer. Region layer requests must contain a ``group-by`` tag whose value is a country ISO code.
        :type requests: [GeomapBackendRequest]

        :param style: Geomap Style.
        :type style: GeomapStyle

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: GeomapWidgetDefinitionType

        :param view: Geomap View.
        :type view: GeomapView
        """
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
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
        self_.style = style
        self_.type = type
        self_.view = view
