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
    from datadog_api_client.v1_20270101.model.funnel_group_by_display import FunnelGroupByDisplay
    from datadog_api_client.v1_20270101.model.funnel_widget_definition_requests_item import (
        FunnelWidgetDefinitionRequestsItem,
    )
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.funnel_widget_definition_type import FunnelWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.legacy_funnel_request import LegacyFunnelRequest
    from datadog_api_client.v1_20270101.model.user_journey_funnel_request import UserJourneyFunnelRequest
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class FunnelWidgetDefinition(ModelNormal):
    validations = {
        "requests": {
            "max_items": 1,
            "min_items": 1,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.funnel_group_by_display import FunnelGroupByDisplay
        from datadog_api_client.v1_20270101.model.funnel_widget_definition_requests_item import (
            FunnelWidgetDefinitionRequestsItem,
        )
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.funnel_widget_definition_type import FunnelWidgetDefinitionType

        return {
            "description": (str,),
            "grouped_display": (FunnelGroupByDisplay,),
            "notes": (str,),
            "requests": ([FunnelWidgetDefinitionRequestsItem],),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (FunnelWidgetDefinitionType,),
        }

    attribute_map = {
        "description": "description",
        "grouped_display": "grouped_display",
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
        requests: List[Union[FunnelWidgetDefinitionRequestsItem, LegacyFunnelRequest, UserJourneyFunnelRequest]],
        type: FunnelWidgetDefinitionType,
        description: Union[str, UnsetType] = unset,
        grouped_display: Union[FunnelGroupByDisplay, UnsetType] = unset,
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
        The funnel visualization displays a funnel of user sessions that maps a sequence of view navigation and user interaction in your application.

        :param description: The description of the widget.
        :type description: str, optional

        :param grouped_display: Defines how group-by are displayed in the funnel with a steps viz

            * stacked: the group-by are displayed on a single bar on top of each other
            * side_by_side: the group-by are displayed as a side-by-side bar chart for each step
        :type grouped_display: FunnelGroupByDisplay, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: List of widget requests.
        :type requests: [FunnelWidgetDefinitionRequestsItem]

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: FunnelWidgetDefinitionType
        """
        if description is not unset:
            kwargs["description"] = description
        if grouped_display is not unset:
            kwargs["grouped_display"] = grouped_display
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
