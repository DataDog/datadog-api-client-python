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
    from datadog_api_client.v1_20270101.model.hostmap_projection import HostmapProjection
    from datadog_api_client.v1_20270101.model.dataset_list_query import DatasetListQuery
    from datadog_api_client.v1_20270101.model.data_projection_request_type import DataProjectionRequestType
    from datadog_api_client.v1_20270101.model.hostmap_style import HostmapStyle


class HostmapDataProjectionRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.threshold_formatting_rule import ThresholdFormattingRule
        from datadog_api_client.v1_20270101.model.hostmap_projection import HostmapProjection
        from datadog_api_client.v1_20270101.model.dataset_list_query import DatasetListQuery
        from datadog_api_client.v1_20270101.model.data_projection_request_type import DataProjectionRequestType
        from datadog_api_client.v1_20270101.model.hostmap_style import HostmapStyle

        return {
            "conditional_formats": ([ThresholdFormattingRule],),
            "limit": (float,),
            "no_group_hosts": (bool,),
            "no_metric_hosts": (bool,),
            "projection": (HostmapProjection,),
            "query": (DatasetListQuery,),
            "request_type": (DataProjectionRequestType,),
            "style": (HostmapStyle,),
        }

    attribute_map = {
        "conditional_formats": "conditional_formats",
        "limit": "limit",
        "no_group_hosts": "no_group_hosts",
        "no_metric_hosts": "no_metric_hosts",
        "projection": "projection",
        "query": "query",
        "request_type": "request_type",
        "style": "style",
    }

    def __init__(
        self_,
        projection: HostmapProjection,
        query: DatasetListQuery,
        request_type: DataProjectionRequestType,
        conditional_formats: Union[List[ThresholdFormattingRule], UnsetType] = unset,
        limit: Union[float, UnsetType] = unset,
        no_group_hosts: Union[bool, UnsetType] = unset,
        no_metric_hosts: Union[bool, UnsetType] = unset,
        style: Union[HostmapStyle, UnsetType] = unset,
        **kwargs,
    ):
        """
        Requests shape for hostmap widgets backed by DDSQL published datasets,
        mapping dataset columns to map dimensions via a projection.

        :param conditional_formats: Conditional formatting rules.
        :type conditional_formats: [ThresholdFormattingRule], optional

        :param limit: Limit.
        :type limit: float, optional

        :param no_group_hosts: Whether to show nodes without group assignments.
        :type no_group_hosts: bool, optional

        :param no_metric_hosts: Whether to show nodes without metric values.
        :type no_metric_hosts: bool, optional

        :param projection: Projection for the DDSQL host map request. Maps dataset columns to map dimensions: ``node`` identifies the entity, repeated ``group`` entries define the grouping hierarchy (outermost first), and ``fill`` / ``size`` drive the tile color and size.
        :type projection: HostmapProjection

        :param query: Query that lists the rows of a published dataset (a DDSQL query) without aggregation.
        :type query: DatasetListQuery

        :param request_type: Data projection request type discriminator.
        :type request_type: DataProjectionRequestType

        :param style: Deprecated - Style applied to the legacy metric-based host map widget.
        :type style: HostmapStyle, optional
        """
        if conditional_formats is not unset:
            kwargs["conditional_formats"] = conditional_formats
        if limit is not unset:
            kwargs["limit"] = limit
        if no_group_hosts is not unset:
            kwargs["no_group_hosts"] = no_group_hosts
        if no_metric_hosts is not unset:
            kwargs["no_metric_hosts"] = no_metric_hosts
        if style is not unset:
            kwargs["style"] = style
        super().__init__(kwargs)

        self_.projection = projection
        self_.query = query
        self_.request_type = request_type
