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
    from datadog_api_client.v1_20270101.model.point_plot_projection import PointPlotProjection
    from datadog_api_client.v1_20270101.model.events_platform_data_projection_query import (
        EventsPlatformDataProjectionQuery,
    )
    from datadog_api_client.v1_20270101.model.data_projection_request_type import DataProjectionRequestType


class PointPlotDataProjectionRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.point_plot_projection import PointPlotProjection
        from datadog_api_client.v1_20270101.model.events_platform_data_projection_query import (
            EventsPlatformDataProjectionQuery,
        )
        from datadog_api_client.v1_20270101.model.data_projection_request_type import DataProjectionRequestType

        return {
            "limit": (float,),
            "projection": (PointPlotProjection,),
            "query": (EventsPlatformDataProjectionQuery,),
            "request_type": (DataProjectionRequestType,),
        }

    attribute_map = {
        "limit": "limit",
        "projection": "projection",
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(
        self_,
        projection: PointPlotProjection,
        query: EventsPlatformDataProjectionQuery,
        request_type: DataProjectionRequestType,
        limit: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        Point Plot Data Projection Request.

        :param limit: Limit.
        :type limit: float, optional

        :param projection: Point Plot Projection.
        :type projection: PointPlotProjection

        :param query: Non-aggregated query over events platform data, matching data points directly
        :type query: EventsPlatformDataProjectionQuery

        :param request_type: Data projection request type discriminator.
        :type request_type: DataProjectionRequestType
        """
        if limit is not unset:
            kwargs["limit"] = limit
        super().__init__(kwargs)

        self_.projection = projection
        self_.query = query
        self_.request_type = request_type
