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
    from datadog_api_client.v1_20270101.model.has_search_bar import HasSearchBar
    from datadog_api_client.v1_20270101.model.all_list_request_variants import AllListRequestVariants
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.list_stream_widget_definition_type import ListStreamWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.list_stream_request import ListStreamRequest
    from datadog_api_client.v1_20270101.model.composite_stream_request import CompositeStreamRequest
    from datadog_api_client.v1_20270101.model.dataset_list_request import DatasetListRequest
    from datadog_api_client.v1_20270101.model.infrastructure_list_request import InfrastructureListRequest
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class ListStreamWidgetDefinition(ModelNormal):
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
        from datadog_api_client.v1_20270101.model.has_search_bar import HasSearchBar
        from datadog_api_client.v1_20270101.model.all_list_request_variants import AllListRequestVariants
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.list_stream_widget_definition_type import (
            ListStreamWidgetDefinitionType,
        )

        return {
            "description": (str,),
            "has_search_bar": (HasSearchBar,),
            "notes": (str,),
            "requests": ([AllListRequestVariants],),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (ListStreamWidgetDefinitionType,),
        }

    attribute_map = {
        "description": "description",
        "has_search_bar": "has_search_bar",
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
        requests: List[
            Union[
                AllListRequestVariants,
                ListStreamRequest,
                CompositeStreamRequest,
                DatasetListRequest,
                InfrastructureListRequest,
            ]
        ],
        type: ListStreamWidgetDefinitionType,
        description: Union[str, UnsetType] = unset,
        has_search_bar: Union[HasSearchBar, UnsetType] = unset,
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
        The list stream visualization displays a table of recent events in your application that
        match a search criteria using user-defined columns.

        :param description: The description of the widget.
        :type description: str, optional

        :param has_search_bar: Has Search Bar.
        :type has_search_bar: HasSearchBar, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: List of widget requests.
        :type requests: [AllListRequestVariants]

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: ListStreamWidgetDefinitionType
        """
        if description is not unset:
            kwargs["description"] = description
        if has_search_bar is not unset:
            kwargs["has_search_bar"] = has_search_bar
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
