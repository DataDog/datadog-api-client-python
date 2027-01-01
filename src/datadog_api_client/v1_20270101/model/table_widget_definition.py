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
    from datadog_api_client.v1_20270101.model.has_search_bar import HasSearchBar
    from datadog_api_client.v1_20270101.model.query_table_backend_request import QueryTableBackendRequest
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.table_widget_definition_type import TableWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.query_table_backend_request_q import QueryTableBackendRequestQ
    from datadog_api_client.v1_20270101.model.query_table_backend_request_log_query import (
        QueryTableBackendRequestLogQuery,
    )
    from datadog_api_client.v1_20270101.model.query_table_backend_request_apm_query import (
        QueryTableBackendRequestApmQuery,
    )
    from datadog_api_client.v1_20270101.model.query_table_backend_request_network_query import (
        QueryTableBackendRequestNetworkQuery,
    )
    from datadog_api_client.v1_20270101.model.query_table_backend_request_rum_query import (
        QueryTableBackendRequestRumQuery,
    )
    from datadog_api_client.v1_20270101.model.query_table_backend_request_security_query import (
        QueryTableBackendRequestSecurityQuery,
    )
    from datadog_api_client.v1_20270101.model.query_table_backend_request_event_query import (
        QueryTableBackendRequestEventQuery,
    )
    from datadog_api_client.v1_20270101.model.query_table_backend_request_profile_metrics_query import (
        QueryTableBackendRequestProfileMetricsQuery,
    )
    from datadog_api_client.v1_20270101.model.query_table_backend_request_audit_query import (
        QueryTableBackendRequestAuditQuery,
    )
    from datadog_api_client.v1_20270101.model.query_table_backend_request_apm_stats_query import (
        QueryTableBackendRequestApmStatsQuery,
    )
    from datadog_api_client.v1_20270101.model.query_table_backend_request_table_formula import (
        QueryTableBackendRequestTableFormula,
    )
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class TableWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.has_search_bar import HasSearchBar
        from datadog_api_client.v1_20270101.model.query_table_backend_request import QueryTableBackendRequest
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.table_widget_definition_type import TableWidgetDefinitionType

        return {
            "auto_horizontal_scrolling": (bool,),
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "has_search_bar": (HasSearchBar,),
            "notes": (str,),
            "num_sticky_columns": (float,),
            "requests": ([QueryTableBackendRequest],),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (TableWidgetDefinitionType,),
        }

    attribute_map = {
        "auto_horizontal_scrolling": "auto_horizontal_scrolling",
        "custom_links": "custom_links",
        "description": "description",
        "has_search_bar": "has_search_bar",
        "notes": "notes",
        "num_sticky_columns": "num_sticky_columns",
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
                QueryTableBackendRequest,
                QueryTableBackendRequestQ,
                QueryTableBackendRequestLogQuery,
                QueryTableBackendRequestApmQuery,
                QueryTableBackendRequestNetworkQuery,
                QueryTableBackendRequestRumQuery,
                QueryTableBackendRequestSecurityQuery,
                QueryTableBackendRequestEventQuery,
                QueryTableBackendRequestProfileMetricsQuery,
                QueryTableBackendRequestAuditQuery,
                QueryTableBackendRequestApmStatsQuery,
                QueryTableBackendRequestTableFormula,
            ]
        ],
        type: TableWidgetDefinitionType,
        auto_horizontal_scrolling: Union[bool, UnsetType] = unset,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        has_search_bar: Union[HasSearchBar, UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
        num_sticky_columns: Union[float, UnsetType] = unset,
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
        The table visualization is available on dashboards. It displays columns of metrics grouped by tag key.

        :param auto_horizontal_scrolling: Auto horizontal scrolling.
        :type auto_horizontal_scrolling: bool, optional

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param has_search_bar: Has Search Bar.
        :type has_search_bar: HasSearchBar, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param num_sticky_columns: Num sticky columns.
        :type num_sticky_columns: float, optional

        :param requests: List of widget requests.
        :type requests: [QueryTableBackendRequest]

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: TableWidgetDefinitionType
        """
        if auto_horizontal_scrolling is not unset:
            kwargs["auto_horizontal_scrolling"] = auto_horizontal_scrolling
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
        if has_search_bar is not unset:
            kwargs["has_search_bar"] = has_search_bar
        if notes is not unset:
            kwargs["notes"] = notes
        if num_sticky_columns is not unset:
            kwargs["num_sticky_columns"] = num_sticky_columns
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
