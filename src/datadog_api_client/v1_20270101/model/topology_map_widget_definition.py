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
    from datadog_api_client.v1_20270101.model.custom_topology_map_inline_data import CustomTopologyMapInlineData
    from datadog_api_client.v1_20270101.model.custom_topology_map_layout import CustomTopologyMapLayout
    from datadog_api_client.v1_20270101.model.topology_map_widget_definition_requests import (
        TopologyMapWidgetDefinitionRequests,
    )
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.topology_map_widget_definition_type import TopologyMapWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.service_map_topology_request import ServiceMapTopologyRequest
    from datadog_api_client.v1_20270101.model.data_streams_topology_request import DataStreamsTopologyRequest
    from datadog_api_client.v1_20270101.model.network_path_topology_request import NetworkPathTopologyRequest
    from datadog_api_client.v1_20270101.model.data_observability_lineage_topology_request import (
        DataObservabilityLineageTopologyRequest,
    )
    from datadog_api_client.v1_20270101.model.custom_topology_map_tile_def_request import (
        CustomTopologyMapTileDefRequest,
    )
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class TopologyMapWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.custom_topology_map_inline_data import CustomTopologyMapInlineData
        from datadog_api_client.v1_20270101.model.custom_topology_map_layout import CustomTopologyMapLayout
        from datadog_api_client.v1_20270101.model.topology_map_widget_definition_requests import (
            TopologyMapWidgetDefinitionRequests,
        )
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.topology_map_widget_definition_type import (
            TopologyMapWidgetDefinitionType,
        )

        return {
            "custom_links": ([WidgetCustomLink],),
            "data": (CustomTopologyMapInlineData,),
            "description": (str,),
            "layout": (CustomTopologyMapLayout,),
            "notes": (str,),
            "requests": (TopologyMapWidgetDefinitionRequests,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (TopologyMapWidgetDefinitionType,),
        }

    attribute_map = {
        "custom_links": "custom_links",
        "data": "data",
        "description": "description",
        "layout": "layout",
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
        requests: Union[
            TopologyMapWidgetDefinitionRequests,
            List[ServiceMapTopologyRequest],
            List[DataStreamsTopologyRequest],
            List[NetworkPathTopologyRequest],
            List[DataObservabilityLineageTopologyRequest],
            List[CustomTopologyMapTileDefRequest],
        ],
        type: TopologyMapWidgetDefinitionType,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        data: Union[CustomTopologyMapInlineData, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        layout: Union[CustomTopologyMapLayout, UnsetType] = unset,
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
        This widget displays a topology of nodes and edges for different data sources. It replaces the service map widget.

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param data: Custom Topology Map Inline Data.
        :type data: CustomTopologyMapInlineData, optional

        :param description: The description of the widget.
        :type description: str, optional

        :param layout: Algorithm for positioning nodes and edges.
        :type layout: CustomTopologyMapLayout, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: Topology request or list of custom topology requests to display in the widget.
        :type requests: TopologyMapWidgetDefinitionRequests

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: TopologyMapWidgetDefinitionType
        """
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if data is not unset:
            kwargs["data"] = data
        if description is not unset:
            kwargs["description"] = description
        if layout is not unset:
            kwargs["layout"] = layout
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
