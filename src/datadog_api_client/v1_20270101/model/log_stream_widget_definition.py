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
    from datadog_api_client.v1_20270101.model.message_display import MessageDisplay
    from datadog_api_client.v1_20270101.model.sort_pair import SortPair
    from datadog_api_client.v1_20270101.model.storage_type import StorageType
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.log_stream_widget_definition_type import LogStreamWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class LogStreamWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.message_display import MessageDisplay
        from datadog_api_client.v1_20270101.model.sort_pair import SortPair
        from datadog_api_client.v1_20270101.model.storage_type import StorageType
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.log_stream_widget_definition_type import LogStreamWidgetDefinitionType

        return {
            "columns": ([str],),
            "cross_org_uuids": ([str],),
            "description": (str,),
            "indexes": ([str],),
            "message_display": (MessageDisplay,),
            "notes": (str,),
            "query": (str,),
            "show_date_column": (bool,),
            "show_message_column": (bool,),
            "sort": (SortPair,),
            "storage": (StorageType,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (LogStreamWidgetDefinitionType,),
        }

    attribute_map = {
        "columns": "columns",
        "cross_org_uuids": "cross_org_uuids",
        "description": "description",
        "indexes": "indexes",
        "message_display": "message_display",
        "notes": "notes",
        "query": "query",
        "show_date_column": "show_date_column",
        "show_message_column": "show_message_column",
        "sort": "sort",
        "storage": "storage",
        "time": "time",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
    }

    def __init__(
        self_,
        type: LogStreamWidgetDefinitionType,
        columns: Union[List[str], UnsetType] = unset,
        cross_org_uuids: Union[List[str], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        indexes: Union[List[str], UnsetType] = unset,
        message_display: Union[MessageDisplay, UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
        show_date_column: Union[bool, UnsetType] = unset,
        show_message_column: Union[bool, UnsetType] = unset,
        sort: Union[SortPair, UnsetType] = unset,
        storage: Union[StorageType, UnsetType] = unset,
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
        The Log Stream displays a log flow matching the defined query.

        :param columns: Columns to display.
        :type columns: [str], optional

        :param cross_org_uuids: Source organization UUIDs for cross-organization queries.
        :type cross_org_uuids: [str], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param indexes: An array of index names to query in the stream. Use [] to query all indexes at once.
        :type indexes: [str], optional

        :param message_display: Message Display.
        :type message_display: MessageDisplay, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param query: Query.
        :type query: str, optional

        :param show_date_column: Show date column.
        :type show_date_column: bool, optional

        :param show_message_column: Show message column.
        :type show_message_column: bool, optional

        :param sort: Sort Pair.
        :type sort: SortPair, optional

        :param storage: Storage Type.
        :type storage: StorageType, optional

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: LogStreamWidgetDefinitionType
        """
        if columns is not unset:
            kwargs["columns"] = columns
        if cross_org_uuids is not unset:
            kwargs["cross_org_uuids"] = cross_org_uuids
        if description is not unset:
            kwargs["description"] = description
        if indexes is not unset:
            kwargs["indexes"] = indexes
        if message_display is not unset:
            kwargs["message_display"] = message_display
        if notes is not unset:
            kwargs["notes"] = notes
        if query is not unset:
            kwargs["query"] = query
        if show_date_column is not unset:
            kwargs["show_date_column"] = show_date_column
        if show_message_column is not unset:
            kwargs["show_message_column"] = show_message_column
        if sort is not unset:
            kwargs["sort"] = sort
        if storage is not unset:
            kwargs["storage"] = storage
        if time is not unset:
            kwargs["time"] = time
        if title is not unset:
            kwargs["title"] = title
        if title_align is not unset:
            kwargs["title_align"] = title_align
        if title_size is not unset:
            kwargs["title_size"] = title_size
        super().__init__(kwargs)

        self_.type = type
