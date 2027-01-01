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
    from datadog_api_client.v1_20270101.model.toplist_backend_request import ToplistBackendRequest
    from datadog_api_client.v1_20270101.model.widget_display_style import WidgetDisplayStyle
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.toplist_widget_definition_type import ToplistWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.formatted_scalar_formula_request import FormattedScalarFormulaRequest
    from datadog_api_client.v1_20270101.model.toplist_backend_request_q import ToplistBackendRequestQ
    from datadog_api_client.v1_20270101.model.toplist_backend_request_log_query import ToplistBackendRequestLogQuery
    from datadog_api_client.v1_20270101.model.toplist_backend_request_apm_query import ToplistBackendRequestApmQuery
    from datadog_api_client.v1_20270101.model.toplist_backend_request_network_query import (
        ToplistBackendRequestNetworkQuery,
    )
    from datadog_api_client.v1_20270101.model.toplist_backend_request_rum_query import ToplistBackendRequestRumQuery
    from datadog_api_client.v1_20270101.model.toplist_backend_request_security_query import (
        ToplistBackendRequestSecurityQuery,
    )
    from datadog_api_client.v1_20270101.model.toplist_backend_request_event_query import ToplistBackendRequestEventQuery
    from datadog_api_client.v1_20270101.model.toplist_backend_request_profile_metrics_query import (
        ToplistBackendRequestProfileMetricsQuery,
    )
    from datadog_api_client.v1_20270101.model.toplist_backend_request_audit_query import ToplistBackendRequestAuditQuery
    from datadog_api_client.v1_20270101.model.toplist_backend_request_process_query import (
        ToplistBackendRequestProcessQuery,
    )
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class ToplistWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.toplist_backend_request import ToplistBackendRequest
        from datadog_api_client.v1_20270101.model.widget_display_style import WidgetDisplayStyle
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.toplist_widget_definition_type import ToplistWidgetDefinitionType

        return {
            "custom_links": ([WidgetCustomLink],),
            "description": (str,),
            "notes": (str,),
            "requests": ([ToplistBackendRequest],),
            "style": (WidgetDisplayStyle,),
            "time": (WidgetTime,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (ToplistWidgetDefinitionType,),
        }

    attribute_map = {
        "custom_links": "custom_links",
        "description": "description",
        "notes": "notes",
        "requests": "requests",
        "style": "style",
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
                ToplistBackendRequest,
                FormattedScalarFormulaRequest,
                ToplistBackendRequestQ,
                ToplistBackendRequestLogQuery,
                ToplistBackendRequestApmQuery,
                ToplistBackendRequestNetworkQuery,
                ToplistBackendRequestRumQuery,
                ToplistBackendRequestSecurityQuery,
                ToplistBackendRequestEventQuery,
                ToplistBackendRequestProfileMetricsQuery,
                ToplistBackendRequestAuditQuery,
                ToplistBackendRequestProcessQuery,
            ]
        ],
        type: ToplistWidgetDefinitionType,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
        style: Union[WidgetDisplayStyle, UnsetType] = unset,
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
        The top list visualization enables you to display a list of Tag value like hostname or service with the most or least of any metric value, such as highest consumers of CPU, hosts with the least disk space, etc.

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param description: The description of the widget.
        :type description: str, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param requests: List of widget requests.
        :type requests: [ToplistBackendRequest]

        :param style: Visual style configuration for bar chart and toplist widgets.
        :type style: WidgetDisplayStyle, optional

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: ToplistWidgetDefinitionType
        """
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if description is not unset:
            kwargs["description"] = description
        if notes is not unset:
            kwargs["notes"] = notes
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
