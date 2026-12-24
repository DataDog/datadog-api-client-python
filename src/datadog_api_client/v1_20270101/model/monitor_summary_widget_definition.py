# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition_color_preference import (
        MonitorSummaryWidgetDefinitionColorPreference,
    )
    from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition_display_format import (
        MonitorSummaryWidgetDefinitionDisplayFormat,
    )
    from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition_last_triggered_format import (
        MonitorSummaryWidgetDefinitionLastTriggeredFormat,
    )
    from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition_summary_type import (
        MonitorSummaryWidgetDefinitionSummaryType,
    )
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition_type import (
        MonitorSummaryWidgetDefinitionType,
    )


class MonitorSummaryWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition_color_preference import (
            MonitorSummaryWidgetDefinitionColorPreference,
        )
        from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition_display_format import (
            MonitorSummaryWidgetDefinitionDisplayFormat,
        )
        from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition_last_triggered_format import (
            MonitorSummaryWidgetDefinitionLastTriggeredFormat,
        )
        from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition_summary_type import (
            MonitorSummaryWidgetDefinitionSummaryType,
        )
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.monitor_summary_widget_definition_type import (
            MonitorSummaryWidgetDefinitionType,
        )

        return {
            "color_preference": (MonitorSummaryWidgetDefinitionColorPreference,),
            "count": (float,),
            "description": (str,),
            "display_format": (MonitorSummaryWidgetDefinitionDisplayFormat,),
            "hide_zero_counts": (bool,),
            "last_triggered_format": (MonitorSummaryWidgetDefinitionLastTriggeredFormat,),
            "notes": (str,),
            "query": (str,),
            "show_investigation": (bool,),
            "show_last_triggered": (bool,),
            "show_priority": (bool,),
            "show_status": (bool,),
            "show_sub_groups": (bool,),
            "sort": (str,),
            "start": (float,),
            "summary_type": (MonitorSummaryWidgetDefinitionSummaryType,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (MonitorSummaryWidgetDefinitionType,),
        }

    attribute_map = {
        "color_preference": "color_preference",
        "count": "count",
        "description": "description",
        "display_format": "display_format",
        "hide_zero_counts": "hide_zero_counts",
        "last_triggered_format": "last_triggered_format",
        "notes": "notes",
        "query": "query",
        "show_investigation": "show_investigation",
        "show_last_triggered": "show_last_triggered",
        "show_priority": "show_priority",
        "show_status": "show_status",
        "show_sub_groups": "show_sub_groups",
        "sort": "sort",
        "start": "start",
        "summary_type": "summary_type",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
    }

    def __init__(
        self_,
        query: str,
        type: MonitorSummaryWidgetDefinitionType,
        color_preference: Union[MonitorSummaryWidgetDefinitionColorPreference, UnsetType] = unset,
        count: Union[float, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        display_format: Union[MonitorSummaryWidgetDefinitionDisplayFormat, UnsetType] = unset,
        hide_zero_counts: Union[bool, UnsetType] = unset,
        last_triggered_format: Union[MonitorSummaryWidgetDefinitionLastTriggeredFormat, UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
        show_investigation: Union[bool, UnsetType] = unset,
        show_last_triggered: Union[bool, UnsetType] = unset,
        show_priority: Union[bool, UnsetType] = unset,
        show_status: Union[bool, UnsetType] = unset,
        show_sub_groups: Union[bool, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        start: Union[float, UnsetType] = unset,
        summary_type: Union[MonitorSummaryWidgetDefinitionSummaryType, UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        title_align: Union[WidgetTextAlign, UnsetType] = unset,
        title_size: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The monitor summary widget displays a summary view of all your Datadog monitors, or a subset based on a query.

        :param color_preference: Monitor Summary Widget Definition Color Preference.
        :type color_preference: MonitorSummaryWidgetDefinitionColorPreference, optional

        :param count: Count.
        :type count: float, optional

        :param description: The description of the widget.
        :type description: str, optional

        :param display_format: Monitor Summary Widget Definition Display Format.
        :type display_format: MonitorSummaryWidgetDefinitionDisplayFormat, optional

        :param hide_zero_counts: Hide zero counts.
        :type hide_zero_counts: bool, optional

        :param last_triggered_format: Monitor Summary Widget Definition Last Triggered Format.
        :type last_triggered_format: MonitorSummaryWidgetDefinitionLastTriggeredFormat, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param query: Query.
        :type query: str

        :param show_investigation: Show investigation.
        :type show_investigation: bool, optional

        :param show_last_triggered: Show last triggered.
        :type show_last_triggered: bool, optional

        :param show_priority: Show priority.
        :type show_priority: bool, optional

        :param show_status: Show status.
        :type show_status: bool, optional

        :param show_sub_groups: Show sub groups.
        :type show_sub_groups: bool, optional

        :param sort: Sorting configuration for the results.
        :type sort: str, optional

        :param start: The start of the list. Typically 0.
        :type start: float, optional

        :param summary_type: Monitor Summary Widget Definition Summary Type.
        :type summary_type: MonitorSummaryWidgetDefinitionSummaryType, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: MonitorSummaryWidgetDefinitionType
        """
        if color_preference is not unset:
            kwargs["color_preference"] = color_preference
        if count is not unset:
            kwargs["count"] = count
        if description is not unset:
            kwargs["description"] = description
        if display_format is not unset:
            kwargs["display_format"] = display_format
        if hide_zero_counts is not unset:
            kwargs["hide_zero_counts"] = hide_zero_counts
        if last_triggered_format is not unset:
            kwargs["last_triggered_format"] = last_triggered_format
        if notes is not unset:
            kwargs["notes"] = notes
        if show_investigation is not unset:
            kwargs["show_investigation"] = show_investigation
        if show_last_triggered is not unset:
            kwargs["show_last_triggered"] = show_last_triggered
        if show_priority is not unset:
            kwargs["show_priority"] = show_priority
        if show_status is not unset:
            kwargs["show_status"] = show_status
        if show_sub_groups is not unset:
            kwargs["show_sub_groups"] = show_sub_groups
        if sort is not unset:
            kwargs["sort"] = sort
        if start is not unset:
            kwargs["start"] = start
        if summary_type is not unset:
            kwargs["summary_type"] = summary_type
        if title is not unset:
            kwargs["title"] = title
        if title_align is not unset:
            kwargs["title_align"] = title_align
        if title_size is not unset:
            kwargs["title_size"] = title_size
        super().__init__(kwargs)

        self_.query = query
        self_.type = type
