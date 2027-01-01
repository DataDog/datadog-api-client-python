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
    from datadog_api_client.v1_20270101.model.threshold_formatting_rule import ThresholdFormattingRule
    from datadog_api_client.v1_20270101.model.geomap_points_projection import GeomapPointsProjection
    from datadog_api_client.v1_20270101.model.data_projection_query import DataProjectionQuery
    from datadog_api_client.v1_20270101.model.data_projection_request_type import DataProjectionRequestType
    from datadog_api_client.v1_20270101.model.request_style import RequestStyle
    from datadog_api_client.v1_20270101.model.text_formatting_rule import TextFormattingRule
    from datadog_api_client.v1_20270101.model.aggregate_augmented_query import AggregateAugmentedQuery
    from datadog_api_client.v1_20270101.model.events_platform_data_projection_query_definition import (
        EventsPlatformDataProjectionQueryDefinition,
    )
    from datadog_api_client.v1_20270101.model.dataset_list_query import DatasetListQuery


class GeomapBackendPointsRequestDataProjection(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.threshold_formatting_rule import ThresholdFormattingRule
        from datadog_api_client.v1_20270101.model.geomap_points_projection import GeomapPointsProjection
        from datadog_api_client.v1_20270101.model.data_projection_query import DataProjectionQuery
        from datadog_api_client.v1_20270101.model.data_projection_request_type import DataProjectionRequestType
        from datadog_api_client.v1_20270101.model.request_style import RequestStyle
        from datadog_api_client.v1_20270101.model.text_formatting_rule import TextFormattingRule

        return {
            "conditional_formats": ([ThresholdFormattingRule],),
            "limit": (float,),
            "projection": (GeomapPointsProjection,),
            "query": (DataProjectionQuery,),
            "request_type": (DataProjectionRequestType,),
            "style": (RequestStyle,),
            "text_formats": ([TextFormattingRule],),
        }

    attribute_map = {
        "conditional_formats": "conditional_formats",
        "limit": "limit",
        "projection": "projection",
        "query": "query",
        "request_type": "request_type",
        "style": "style",
        "text_formats": "text_formats",
    }

    def __init__(
        self_,
        projection: GeomapPointsProjection,
        query: Union[
            DataProjectionQuery, AggregateAugmentedQuery, EventsPlatformDataProjectionQueryDefinition, DatasetListQuery
        ],
        request_type: DataProjectionRequestType,
        conditional_formats: Union[List[ThresholdFormattingRule], UnsetType] = unset,
        limit: Union[float, UnsetType] = unset,
        style: Union[RequestStyle, UnsetType] = unset,
        text_formats: Union[List[TextFormattingRule], UnsetType] = unset,
        **kwargs,
    ):
        """
        Geomap Backend Points Request Data Projection.

        :param conditional_formats: Conditional formatting rules.
        :type conditional_formats: [ThresholdFormattingRule], optional

        :param limit: Limit.
        :type limit: float, optional

        :param projection: Geomap Points Projection.
        :type projection: GeomapPointsProjection

        :param query: Data Projection Query.
        :type query: DataProjectionQuery

        :param request_type: Data projection request type discriminator.
        :type request_type: DataProjectionRequestType

        :param style: Request Style.
        :type style: RequestStyle, optional

        :param text_formats: Text formats.
        :type text_formats: [TextFormattingRule], optional
        """
        if conditional_formats is not unset:
            kwargs["conditional_formats"] = conditional_formats
        if limit is not unset:
            kwargs["limit"] = limit
        if style is not unset:
            kwargs["style"] = style
        if text_formats is not unset:
            kwargs["text_formats"] = text_formats
        super().__init__(kwargs)

        self_.projection = projection
        self_.query = query
        self_.request_type = request_type
