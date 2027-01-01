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
    from datadog_api_client.v1_20270101.model.query_value_backend_request import QueryValueBackendRequest
    from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
    from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
    from datadog_api_client.v1_20270101.model.timeseries_background import TimeseriesBackground
    from datadog_api_client.v1_20270101.model.query_value_widget_definition_type import QueryValueWidgetDefinitionType
    from datadog_api_client.v1_20270101.model.context_menu_link import ContextMenuLink
    from datadog_api_client.v1_20270101.model.user_defined_link import UserDefinedLink
    from datadog_api_client.v1_20270101.model.query_value_backend_request_formula import QueryValueBackendRequestFormula
    from datadog_api_client.v1_20270101.model.query_value_backend_request_q import QueryValueBackendRequestQ
    from datadog_api_client.v1_20270101.model.query_value_backend_request_log_query import (
        QueryValueBackendRequestLogQuery,
    )
    from datadog_api_client.v1_20270101.model.query_value_backend_request_apm_query import (
        QueryValueBackendRequestApmQuery,
    )
    from datadog_api_client.v1_20270101.model.query_value_backend_request_network_query import (
        QueryValueBackendRequestNetworkQuery,
    )
    from datadog_api_client.v1_20270101.model.query_value_backend_request_rum_query import (
        QueryValueBackendRequestRumQuery,
    )
    from datadog_api_client.v1_20270101.model.query_value_backend_request_security_query import (
        QueryValueBackendRequestSecurityQuery,
    )
    from datadog_api_client.v1_20270101.model.query_value_backend_request_event_query import (
        QueryValueBackendRequestEventQuery,
    )
    from datadog_api_client.v1_20270101.model.query_value_backend_request_profile_metrics_query import (
        QueryValueBackendRequestProfileMetricsQuery,
    )
    from datadog_api_client.v1_20270101.model.query_value_backend_request_audit_query import (
        QueryValueBackendRequestAuditQuery,
    )
    from datadog_api_client.v1_20270101.model.widget_time_fixed import WidgetTimeFixed
    from datadog_api_client.v1_20270101.model.widget_time_live import WidgetTimeLive
    from datadog_api_client.v1_20270101.model.widget_time_variant3 import WidgetTimeVariant3
    from datadog_api_client.v1_20270101.model.widget_time_live_span import WidgetTimeLiveSpan
    from datadog_api_client.v1_20270101.model.widget_time_variant5 import WidgetTimeVariant5


class QueryValueWidgetDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_custom_link import WidgetCustomLink
        from datadog_api_client.v1_20270101.model.query_value_backend_request import QueryValueBackendRequest
        from datadog_api_client.v1_20270101.model.widget_text_align import WidgetTextAlign
        from datadog_api_client.v1_20270101.model.widget_time import WidgetTime
        from datadog_api_client.v1_20270101.model.timeseries_background import TimeseriesBackground
        from datadog_api_client.v1_20270101.model.query_value_widget_definition_type import (
            QueryValueWidgetDefinitionType,
        )

        return {
            "autoscale": (bool,),
            "custom_links": ([WidgetCustomLink],),
            "custom_unit": (str,),
            "description": (str,),
            "notes": (str,),
            "precision": (float,),
            "requests": ([QueryValueBackendRequest],),
            "text_align": (WidgetTextAlign,),
            "time": (WidgetTime,),
            "timeseries_background": (TimeseriesBackground,),
            "title": (str,),
            "title_align": (WidgetTextAlign,),
            "title_size": (str,),
            "type": (QueryValueWidgetDefinitionType,),
        }

    attribute_map = {
        "autoscale": "autoscale",
        "custom_links": "custom_links",
        "custom_unit": "custom_unit",
        "description": "description",
        "notes": "notes",
        "precision": "precision",
        "requests": "requests",
        "text_align": "text_align",
        "time": "time",
        "timeseries_background": "timeseries_background",
        "title": "title",
        "title_align": "title_align",
        "title_size": "title_size",
        "type": "type",
    }

    def __init__(
        self_,
        requests: List[
            Union[
                QueryValueBackendRequest,
                QueryValueBackendRequestFormula,
                QueryValueBackendRequestQ,
                QueryValueBackendRequestLogQuery,
                QueryValueBackendRequestApmQuery,
                QueryValueBackendRequestNetworkQuery,
                QueryValueBackendRequestRumQuery,
                QueryValueBackendRequestSecurityQuery,
                QueryValueBackendRequestEventQuery,
                QueryValueBackendRequestProfileMetricsQuery,
                QueryValueBackendRequestAuditQuery,
            ]
        ],
        type: QueryValueWidgetDefinitionType,
        autoscale: Union[bool, UnsetType] = unset,
        custom_links: Union[List[Union[WidgetCustomLink, ContextMenuLink, UserDefinedLink]], UnsetType] = unset,
        custom_unit: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        notes: Union[str, UnsetType] = unset,
        precision: Union[float, UnsetType] = unset,
        text_align: Union[WidgetTextAlign, UnsetType] = unset,
        time: Union[
            WidgetTime,
            WidgetTimeFixed,
            WidgetTimeLive,
            WidgetTimeVariant3,
            WidgetTimeLiveSpan,
            WidgetTimeVariant5,
            UnsetType,
        ] = unset,
        timeseries_background: Union[TimeseriesBackground, UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        title_align: Union[WidgetTextAlign, UnsetType] = unset,
        title_size: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Query values display the current value of a given metric, APM, or log query.

        :param autoscale: Autoscale.
        :type autoscale: bool, optional

        :param custom_links: List of custom links.
        :type custom_links: [WidgetCustomLink], optional

        :param custom_unit: Custom unit.
        :type custom_unit: str, optional

        :param description: The description of the widget.
        :type description: str, optional

        :param notes: Optional free-form notes associated with the widget.
        :type notes: str, optional

        :param precision: Number of decimals to show. If not defined, the widget uses the raw value.
        :type precision: float, optional

        :param requests: List of widget requests.
        :type requests: [QueryValueBackendRequest]

        :param text_align: Widget Text Align.
        :type text_align: WidgetTextAlign, optional

        :param time: Widget Time.
        :type time: WidgetTime, optional

        :param timeseries_background: Timeseries Background.
        :type timeseries_background: TimeseriesBackground, optional

        :param title: Title of the widget.
        :type title: str, optional

        :param title_align: Widget Text Align.
        :type title_align: WidgetTextAlign, optional

        :param title_size: Size of the title.
        :type title_size: str, optional

        :param type: Type discriminator.
        :type type: QueryValueWidgetDefinitionType
        """
        if autoscale is not unset:
            kwargs["autoscale"] = autoscale
        if custom_links is not unset:
            kwargs["custom_links"] = custom_links
        if custom_unit is not unset:
            kwargs["custom_unit"] = custom_unit
        if description is not unset:
            kwargs["description"] = description
        if notes is not unset:
            kwargs["notes"] = notes
        if precision is not unset:
            kwargs["precision"] = precision
        if text_align is not unset:
            kwargs["text_align"] = text_align
        if time is not unset:
            kwargs["time"] = time
        if timeseries_background is not unset:
            kwargs["timeseries_background"] = timeseries_background
        if title is not unset:
            kwargs["title"] = title
        if title_align is not unset:
            kwargs["title_align"] = title_align
        if title_size is not unset:
            kwargs["title_size"] = title_size
        super().__init__(kwargs)

        self_.requests = requests
        self_.type = type
