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
    from datadog_api_client.v1_20270101.model.widget_number_format import WidgetNumberFormat
    from datadog_api_client.v1_20270101.model.metrics_histogram_query import MetricsHistogramQuery
    from datadog_api_client.v1_20270101.model.histogram_request_type import HistogramRequestType
    from datadog_api_client.v1_20270101.model.request_style import RequestStyle


class StyledMetricsHistogramRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_number_format import WidgetNumberFormat
        from datadog_api_client.v1_20270101.model.metrics_histogram_query import MetricsHistogramQuery
        from datadog_api_client.v1_20270101.model.histogram_request_type import HistogramRequestType
        from datadog_api_client.v1_20270101.model.request_style import RequestStyle

        return {
            "number_format": (WidgetNumberFormat,),
            "query": (MetricsHistogramQuery,),
            "request_type": (HistogramRequestType,),
            "style": (RequestStyle,),
        }

    attribute_map = {
        "number_format": "number_format",
        "query": "query",
        "request_type": "request_type",
        "style": "style",
    }

    def __init__(
        self_,
        query: MetricsHistogramQuery,
        request_type: HistogramRequestType,
        number_format: Union[WidgetNumberFormat, UnsetType] = unset,
        style: Union[RequestStyle, UnsetType] = unset,
        **kwargs,
    ):
        """
        Metrics histogram request with number formatting and widget style.

        :param number_format: Widget Number Format.
        :type number_format: WidgetNumberFormat, optional

        :param query: Metrics query configuration for histogram requests.
        :type query: MetricsHistogramQuery

        :param request_type: Histogram request type discriminator.
        :type request_type: HistogramRequestType

        :param style: Request Style.
        :type style: RequestStyle, optional
        """
        if number_format is not unset:
            kwargs["number_format"] = number_format
        if style is not unset:
            kwargs["style"] = style
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
