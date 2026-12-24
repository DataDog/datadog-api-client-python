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
    from datadog_api_client.v1_20270101.model.tree_map_widget_definition_color_by import TreeMapWidgetDefinitionColorBy
    from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
    from datadog_api_client.v1_20270101.model.tree_map_widget_definition_group_by import TreeMapWidgetDefinitionGroupBy
    from datadog_api_client.v1_20270101.model.treemap_backend_request import TreemapBackendRequest
    from datadog_api_client.v1_20270101.model.tree_map_widget_definition_size_by import TreeMapWidgetDefinitionSizeBy
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.tree_map_widget_definition_type import TreeMapWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.treemap_backend_request_formula import TreemapBackendRequestFormula
    from datadog_api_client.v1_20270101.model.treemap_backend_request_q import TreemapBackendRequestQ
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class TreeMapWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.tree_map_widget_definition_color_by import (
            TreeMapWidgetDefinitionColorBy,
        )
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.tree_map_widget_definition_group_by import (
            TreeMapWidgetDefinitionGroupBy,
        )
        from datadog_api_client.v1_20270101.model.treemap_backend_request import TreemapBackendRequest
        from datadog_api_client.v1_20270101.model.tree_map_widget_definition_size_by import (
            TreeMapWidgetDefinitionSizeBy,
        )
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.tree_map_widget_definition_type import TreeMapWidgetDefinitionType

        return {
            "color_by": (TreeMapWidgetDefinitionColorBy,),
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "group_by": (TreeMapWidgetDefinitionGroupBy,),
            "notes": (str,),
            "requests": ([TreemapBackendRequest],),
            "size_by": (TreeMapWidgetDefinitionSizeBy,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (TreeMapWidgetDefinitionType,),
        }

    attribute_map = {
        "color_by": "color_by",
        "custom_links": "custom_links",
        "description": "description",
        "group_by": "group_by",
        "notes": "notes",
        "requests": "requests",
        "size_by": "size_by",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
    }

    def __init__(
        self_,
        requests: List[Union[TreemapBackendRequest, TreemapBackendRequestFormula, TreemapBackendRequestQ]],
        type: TreeMapWidgetDefinitionType,
        color_by: Union[TreeMapWidgetDefinitionColorBy, UnsetType] = unset,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        group_by: Union[TreeMapWidgetDefinitionGroupBy, UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
        size_by: Union[TreeMapWidgetDefinitionSizeBy, UnsetType] = unset,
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
        The treemap visualization enables you to display hierarchical and nested data. It is well suited for queries that describe part-whole relationships, such as resource usage by availability zone, data center, or team.

        :param color_by: Tree Map Widget Definition Color By.
        :type color_by: TreeMapWidgetDefinitionColorBy, optional

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param group_by: Grouping for process-memory treemaps: ``process`` , ``user`` , or ``family``.
        :type group_by: TreeMapWidgetDefinitionGroupBy, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: List of widget requests.
        :type requests: [TreemapBackendRequest]

        :param size_by: Tree Map Widget Definition Size By.
        :type size_by: TreeMapWidgetDefinitionSizeBy, optional

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: TreeMapWidgetDefinitionType
        """
        if color_by is not unset:
            kwargs["color_by"] = color_by
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if notes is not unset:
            kwargs["notes"] = notes
        if size_by is not unset:
            kwargs["size_by"] = size_by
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
