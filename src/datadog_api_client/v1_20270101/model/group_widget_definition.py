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
    from datadog_api_client.v1_20270101.model.group_widget_definition_default_state import (
        GroupWidgetDefinitionDefaultState,
    )
    from datadog_api_client.v1_20270101.model.layout_type import LayoutType
    from datadog_api_client.v1_20270101.model.group_widget_definition_type import GroupWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.dashboard_backend_widget import DashboardBackendWidget
    from datadog_api_client.v1_20270101.model.standard_dashboard_backend_widget import StandardDashboardBackendWidget
    from datadog_api_client.v1_20270101.model.wildcard_backend_widget import WildcardBackendWidget


class GroupWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.group_widget_definition_default_state import (
            GroupWidgetDefinitionDefaultState,
        )
        from datadog_api_client.v1_20270101.model.layout_type import LayoutType
        from datadog_api_client.v1_20270101.model.group_widget_definition_type import GroupWidgetDefinitionType
        from datadog_api_client.v1_20270101.model.dashboard_backend_widget import DashboardBackendWidget

        return {
            "background_color": (str,),
            "banner_img": (str,),
            "default_state": (GroupWidgetDefinitionDefaultState,),
            "description": (str,),
            "layout_type": (LayoutType,),
            "show_title": (bool,),
            "title": (str,),
            "type": (GroupWidgetDefinitionType,),
            "widgets": ([DashboardBackendWidget],),
        }

    attribute_map = {
        "background_color": "background_color",
        "banner_img": "banner_img",
        "default_state": "default_state",
        "description": "description",
        "layout_type": "layout_type",
        "show_title": "show_title",
        "title": "title",
        "type": "type",
        "widgets": "widgets",
    }

    def __init__(
        self_,
        layout_type: LayoutType,
        type: GroupWidgetDefinitionType,
        widgets: List[Union[DashboardBackendWidget, StandardDashboardBackendWidget, WildcardBackendWidget]],
        background_color: Union[str, UnsetType] = unset,
        banner_img: Union[str, UnsetType] = unset,
        default_state: Union[GroupWidgetDefinitionDefaultState, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        show_title: Union[bool, UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The group widget allows you to keep similar graphs together on your dashboard. Each group has a custom header, can hold one to many graphs, and is collapsible.

        :param background_color: Background color.
        :type background_color: str, optional

        :param banner_img: Banner img.
        :type banner_img: str, optional

        :param default_state: Group Widget Definition Default State.
        :type default_state: GroupWidgetDefinitionDefaultState, optional

        :param description: The description of the widget.
        :type description: str, optional

        :param layout_type: Layout Type.
        :type layout_type: LayoutType

        :param show_title: Whether to display the title.
        :type show_title: bool, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param type: Type discriminator.
        :type type: GroupWidgetDefinitionType

        :param widgets: List of widgets to display in the group.
        :type widgets: [DashboardBackendWidget]
        """
        if background_color is not unset:
            kwargs["background_color"] = background_color
        if banner_img is not unset:
            kwargs["banner_img"] = banner_img
        if default_state is not unset:
            kwargs["default_state"] = default_state
        if description is not unset:
            kwargs["description"] = description
        if show_title is not unset:
            kwargs["show_title"] = show_title
        if title is not unset:
            kwargs["title"] = title
        super().__init__(kwargs)

        self_.layout_type = layout_type
        self_.type = type
        self_.widgets = widgets
