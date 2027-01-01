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
    from datadog_api_client.v1_20270101.model.hostmap_tile_def_fill_request import HostmapTileDefFillRequest
    from datadog_api_client.v1_20270101.model.metric_request import MetricRequest


class MetricHostmapRequests(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.hostmap_tile_def_fill_request import HostmapTileDefFillRequest
        from datadog_api_client.v1_20270101.model.metric_request import MetricRequest

        return {
            "fill": (HostmapTileDefFillRequest,),
            "size": (MetricRequest,),
        }

    attribute_map = {
        "fill": "fill",
        "size": "size",
    }

    def __init__(
        self_,
        fill: Union[HostmapTileDefFillRequest, UnsetType] = unset,
        size: Union[MetricRequest, UnsetType] = unset,
        **kwargs,
    ):
        """
        Requests shape for hostmap widgets backed by metric queries,
        using fill and size to color and size nodes.

        :param fill: Product type for combining the data-specific part of a widget request with the widget-specific part
        :type fill: HostmapTileDefFillRequest, optional

        :param size: Metric Request.
        :type size: MetricRequest, optional
        """
        if fill is not unset:
            kwargs["fill"] = fill
        if size is not unset:
            kwargs["size"] = size
        super().__init__(kwargs)
