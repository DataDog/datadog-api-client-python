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
    from datadog_api_client.v1_20270101.model.host_map_widget_definition_node_type import (
        HostMapWidgetDefinitionNodeType,
    )
    from datadog_api_client.v1_20270101.model.host_map_widget_definition_requests import HostMapWidgetDefinitionRequests
    from datadog_api_client.v1_20270101.model.host_map_widget_definition_style import HostMapWidgetDefinitionStyle
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.host_map_widget_definition_type import HostMapWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.metric_hostmap_requests import MetricHostmapRequests
    from datadog_api_client.v1_20270101.model.hostmap_infrastructure_request import HostmapInfrastructureRequest
    from datadog_api_client.v1_20270101.model.hostmap_data_projection_request import HostmapDataProjectionRequest
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class HostMapWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.host_map_widget_definition_node_type import (
            HostMapWidgetDefinitionNodeType,
        )
        from datadog_api_client.v1_20270101.model.host_map_widget_definition_requests import (
            HostMapWidgetDefinitionRequests,
        )
        from datadog_api_client.v1_20270101.model.host_map_widget_definition_style import HostMapWidgetDefinitionStyle
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.host_map_widget_definition_type import HostMapWidgetDefinitionType

        return {
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "group": ([str],),
            "no_group_hosts": (bool,),
            "no_metric_hosts": (bool,),
            "node_type": (HostMapWidgetDefinitionNodeType,),
            "notes": (str,),
            "requests": (HostMapWidgetDefinitionRequests,),
            "scope": ([str],),
            "style": (HostMapWidgetDefinitionStyle,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (HostMapWidgetDefinitionType,),
        }

    attribute_map = {
        "custom_links": "custom_links",
        "description": "description",
        "group": "group",
        "no_group_hosts": "no_group_hosts",
        "no_metric_hosts": "no_metric_hosts",
        "node_type": "node_type",
        "notes": "notes",
        "requests": "requests",
        "scope": "scope",
        "style": "style",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
    }

    def __init__(
        self_,
        requests: Union[
            HostMapWidgetDefinitionRequests,
            MetricHostmapRequests,
            HostmapInfrastructureRequest,
            HostmapDataProjectionRequest,
        ],
        type: HostMapWidgetDefinitionType,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        group: Union[List[str], UnsetType] = unset,
        no_group_hosts: Union[bool, UnsetType] = unset,
        no_metric_hosts: Union[bool, UnsetType] = unset,
        node_type: Union[HostMapWidgetDefinitionNodeType, UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
        scope: Union[List[str], UnsetType] = unset,
        style: Union[HostMapWidgetDefinitionStyle, UnsetType] = unset,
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
        The host map widget graphs any metric across your hosts using the same visualization available from the main Host Map page.

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param group: Deprecated - Only used by the legacy metric-based format. Use ``group_by`` (infrastructure) or a ``group`` dimension (DDSQL) inside ``requests`` instead.
        :type group: [str], optional

        :param no_group_hosts: Deprecated - Only used by the legacy metric-based format. Use ``no_group_hosts`` inside ``requests`` instead.
        :type no_group_hosts: bool, optional

        :param no_metric_hosts: Deprecated - Only used by the legacy metric-based format. Use ``no_metric_hosts`` inside ``requests`` instead.
        :type no_metric_hosts: bool, optional

        :param node_type: Deprecated - Only used by the legacy metric-based format. Use ``node_type`` inside ``requests`` instead.
        :type node_type: HostMapWidgetDefinitionNodeType, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: List of widget requests.
        :type requests: HostMapWidgetDefinitionRequests

        :param scope: Deprecated - Only used by the legacy metric-based format. Use ``filter`` inside ``requests`` instead.
        :type scope: [str], optional

        :param style: Host Map Widget Definition Style.
        :type style: HostMapWidgetDefinitionStyle, optional

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: HostMapWidgetDefinitionType
        """
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
        if group is not unset:
            kwargs["group"] = group
        if no_group_hosts is not unset:
            kwargs["no_group_hosts"] = no_group_hosts
        if no_metric_hosts is not unset:
            kwargs["no_metric_hosts"] = no_metric_hosts
        if node_type is not unset:
            kwargs["node_type"] = node_type
        if notes is not unset:
            kwargs["notes"] = notes
        if scope is not unset:
            kwargs["scope"] = scope
        if style is not unset:
            kwargs["style"] = style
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
