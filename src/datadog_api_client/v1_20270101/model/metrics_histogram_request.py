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


class MetricsHistogramRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_number_format import WidgetNumberFormat
        from datadog_api_client.v1_20270101.model.metrics_histogram_query import MetricsHistogramQuery
        from datadog_api_client.v1_20270101.model.histogram_request_type import HistogramRequestType

        return {
            "number_format": (WidgetNumberFormat,),
            "query": (MetricsHistogramQuery,),
            "request_type": (HistogramRequestType,),
        }

    attribute_map = {
        "number_format": "number_format",
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(
        self_,
        query: MetricsHistogramQuery,
        request_type: HistogramRequestType,
        number_format: Union[WidgetNumberFormat, UnsetType] = unset,
        **kwargs,
    ):
        """
        Defines a query over metrics points that returns a histogram
        This request format is used for histogram-of-points queries, which visualize the total counts of how many of the raw data points of the metric fall into each histogram bin. This is usually the 'standard' way of thinking about a histogram. But it is distinct from histogram-of-groups queries (which were implemented first) that first compute a grouped aggregation over the points, and then visualize the count of how many *groups* fall into each histogram bin.

        :param number_format: Widget Number Format.
        :type number_format: WidgetNumberFormat, optional

        :param query: Metrics query configuration for histogram requests.
        :type query: MetricsHistogramQuery

        :param request_type: Histogram request type discriminator.
        :type request_type: HistogramRequestType
        """
        if number_format is not unset:
            kwargs["number_format"] = number_format
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
