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
    from datadog_api_client.v1_20270101.model.list_stream_column import ListStreamColumn
    from datadog_api_client.v1_20270101.model.threshold_formatting_rule import ThresholdFormattingRule
    from datadog_api_client.v1_20270101.model.product_analytics_stream_query import ProductAnalyticsStreamQuery
    from datadog_api_client.v1_20270101.model.list_stream_response_format import ListStreamResponseFormat
    from datadog_api_client.v1_20270101.model.geomap_request_style import GeomapRequestStyle
    from datadog_api_client.v1_20270101.model.text_formatting_rule import TextFormattingRule


class GeomapBackendPointsRequestVariant3(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.list_stream_column import ListStreamColumn
        from datadog_api_client.v1_20270101.model.threshold_formatting_rule import ThresholdFormattingRule
        from datadog_api_client.v1_20270101.model.product_analytics_stream_query import ProductAnalyticsStreamQuery
        from datadog_api_client.v1_20270101.model.list_stream_response_format import ListStreamResponseFormat
        from datadog_api_client.v1_20270101.model.geomap_request_style import GeomapRequestStyle
        from datadog_api_client.v1_20270101.model.text_formatting_rule import TextFormattingRule

        return {
            "columns": ([ListStreamColumn],),
            "conditional_formats": ([ThresholdFormattingRule],),
            "query": (ProductAnalyticsStreamQuery,),
            "response_format": (ListStreamResponseFormat,),
            "style": (GeomapRequestStyle,),
            "text_formats": ([TextFormattingRule],),
        }

    attribute_map = {
        "columns": "columns",
        "conditional_formats": "conditional_formats",
        "query": "query",
        "response_format": "response_format",
        "style": "style",
        "text_formats": "text_formats",
    }

    def __init__(
        self_,
        columns: List[ListStreamColumn],
        query: ProductAnalyticsStreamQuery,
        response_format: ListStreamResponseFormat,
        conditional_formats: Union[List[ThresholdFormattingRule], UnsetType] = unset,
        style: Union[GeomapRequestStyle, UnsetType] = unset,
        text_formats: Union[List[TextFormattingRule], UnsetType] = unset,
        **kwargs,
    ):
        """
        Geomap Backend Points Request Variant3.

        :param columns: Columns to display.
        :type columns: [ListStreamColumn]

        :param conditional_formats: Threshold (numeric) conditional formatting rules may be used by the regions layer or the points layer.
        :type conditional_formats: [ThresholdFormattingRule], optional

        :param query: Product Analytics Stream Query.
        :type query: ProductAnalyticsStreamQuery

        :param response_format: Event list response format discriminator.
        :type response_format: ListStreamResponseFormat

        :param style: Geomap Request Style.
        :type style: GeomapRequestStyle, optional

        :param text_formats: Text formatting rules may be used by the points layer.
        :type text_formats: [TextFormattingRule], optional
        """
        if conditional_formats is not unset:
            kwargs["conditional_formats"] = conditional_formats
        if style is not unset:
            kwargs["style"] = style
        if text_formats is not unset:
            kwargs["text_formats"] = text_formats
        super().__init__(kwargs)

        self_.columns = columns
        self_.query = query
        self_.response_format = response_format
