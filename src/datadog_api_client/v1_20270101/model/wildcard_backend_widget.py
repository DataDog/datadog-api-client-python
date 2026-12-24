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
    from datadog_api_client.v1_20270101.model.wildcard_widget_definition import WildcardWidgetDefinition
    from datadog_api_client.v1_20270101.model.widget_layout import WidgetLayout
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink


class WildcardBackendWidget(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.wildcard_widget_definition import WildcardWidgetDefinition
        from datadog_api_client.v1_20270101.model.widget_layout import WidgetLayout

        return {
            "custom_links": ([WidgetCustomLink],),
            "definition": (WildcardWidgetDefinition,),
            "id": (float,),
            "layout": (WidgetLayout,),
        }

    attribute_map = {
        "custom_links": "custom_links",
        "definition": "definition",
        "id": "id",
        "layout": "layout",
    }

    def __init__(
        self_,
        definition: WildcardWidgetDefinition,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        id: Union[float, UnsetType] = unset,
        layout: Union[WidgetLayout, UnsetType] = unset,
        **kwargs,
    ):
        """
        Wildcard Backend Widget.

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param definition: Custom visualization widget using Vega or Vega-Lite specifications. Combines standard Datadog data requests with a Vega or Vega-Lite JSON specification for flexible, custom visualizations.
        :type definition: WildcardWidgetDefinition

        :param id: ID of the widget.
        :type id: float, optional

        :param layout: The layout for a widget on a ``free`` or **new dashboard layout** dashboard.
        :type layout: WidgetLayout, optional
        """
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if id is not unset:
            kwargs["id"] = id
        if layout is not unset:
            kwargs["layout"] = layout
        super().__init__(kwargs)

        self_.definition = definition
