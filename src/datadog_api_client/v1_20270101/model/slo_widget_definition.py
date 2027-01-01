# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.slo_widget_time_window import SloWidgetTimeWindow
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.slo_widget_definition_type import SLOWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.slo_widget_view_mode import SloWidgetViewMode
    from datadog_api_client.v1_20270101.model.slo_widget_definition_view_type import SLOWidgetDefinitionViewType
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class SLOWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.slo_widget_time_window import SloWidgetTimeWindow
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.slo_widget_definition_type import SLOWidgetDefinitionType
        from datadog_api_client.v1_20270101.model.slo_widget_view_mode import SloWidgetViewMode
        from datadog_api_client.v1_20270101.model.slo_widget_definition_view_type import SLOWidgetDefinitionViewType

        return {
            "additional_query_filters": (str,),
            "description": (str,),
            "global_time_target": (str,),
            "notes": (str,),
            "show_error_budget": (bool,),
            "slo_id": (str, none_type),
            "time": (WidgetTime,),
            "time_windows": ([SloWidgetTimeWindow],),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (SLOWidgetDefinitionType,),
            "view_mode": (SloWidgetViewMode,),
            "view_type": (SLOWidgetDefinitionViewType,),
        }

    attribute_map = {
        "additional_query_filters": "additional_query_filters",
        "description": "description",
        "global_time_target": "global_time_target",
        "notes": "notes",
        "show_error_budget": "show_error_budget",
        "slo_id": "slo_id",
        "time": "time",
        "time_windows": "time_windows",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
        "view_mode": "view_mode",
        "view_type": "view_type",
    }

    def __init__(
        self_,
        show_error_budget: bool,
        slo_id: Union[str, none_type],
        time_windows: List[SloWidgetTimeWindow],
        type: SLOWidgetDefinitionType,
        view_mode: SloWidgetViewMode,
        view_type: SLOWidgetDefinitionViewType,
        additional_query_filters: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        global_time_target: Union[str, UnsetType] = unset,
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
        Use the SLO and uptime widget to track your SLOs (Service Level Objectives) and uptime on dashboards.

        :param additional_query_filters: Additional query filters.
        :type additional_query_filters: str, optional

        :param description: The description of the widget.
        :type description: str, optional

        :param global_time_target: Global time target.
        :type global_time_target: str, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param show_error_budget: Show error budget.
        :type show_error_budget: bool

        :param slo_id: Slo id.
        :type slo_id: str, none_type

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param time_windows: Time windows.
        :type time_windows: [SloWidgetTimeWindow]

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: SLOWidgetDefinitionType

        :param view_mode: Slo Widget View Mode.
        :type view_mode: SloWidgetViewMode

        :param view_type: SLOWidget Definition View Type.
        :type view_type: SLOWidgetDefinitionViewType
        """
        if additional_query_filters is not unset:
            kwargs["additional_query_filters"] = additional_query_filters
        if description is not unset:
            kwargs["description"] = description
        if global_time_target is not unset:
            kwargs["global_time_target"] = global_time_target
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

        self_.show_error_budget = show_error_budget
        self_.slo_id = slo_id
        self_.time_windows = time_windows
        self_.type = type
        self_.view_mode = view_mode
        self_.view_type = view_type
