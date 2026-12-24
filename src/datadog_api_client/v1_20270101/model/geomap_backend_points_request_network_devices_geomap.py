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
    from datadog_api_client.v1_20270101.model.geomap_backend_points_request_network_devices_geomap_query import (
        GeomapBackendPointsRequestNetworkDevicesGeomapQuery,
    )
    from datadog_api_client.v1_20270101.model.geomap_backend_points_request_network_devices_geomap_request_type import (
        GeomapBackendPointsRequestNetworkDevicesGeomapRequestType,
    )
    from datadog_api_client.v1_20270101.model.geomap_backend_points_request_network_devices_geomap_response_format import (
        GeomapBackendPointsRequestNetworkDevicesGeomapResponseFormat,
    )
    from datadog_api_client.v1_20270101.model.geomap_request_style import GeomapRequestStyle
    from datadog_api_client.v1_20270101.model.text_formatting_rule import TextFormattingRule


class GeomapBackendPointsRequestNetworkDevicesGeomap(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.geomap_backend_points_request_network_devices_geomap_query import (
            GeomapBackendPointsRequestNetworkDevicesGeomapQuery,
        )
        from datadog_api_client.v1_20270101.model.geomap_backend_points_request_network_devices_geomap_request_type import (
            GeomapBackendPointsRequestNetworkDevicesGeomapRequestType,
        )
        from datadog_api_client.v1_20270101.model.geomap_backend_points_request_network_devices_geomap_response_format import (
            GeomapBackendPointsRequestNetworkDevicesGeomapResponseFormat,
        )
        from datadog_api_client.v1_20270101.model.geomap_request_style import GeomapRequestStyle
        from datadog_api_client.v1_20270101.model.text_formatting_rule import TextFormattingRule

        return {
            "query": (GeomapBackendPointsRequestNetworkDevicesGeomapQuery,),
            "request_type": (GeomapBackendPointsRequestNetworkDevicesGeomapRequestType,),
            "response_format": (GeomapBackendPointsRequestNetworkDevicesGeomapResponseFormat,),
            "style": (GeomapRequestStyle,),
            "text_formats": ([TextFormattingRule],),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
        "response_format": "response_format",
        "style": "style",
        "text_formats": "text_formats",
    }

    def __init__(
        self_,
        query: GeomapBackendPointsRequestNetworkDevicesGeomapQuery,
        request_type: GeomapBackendPointsRequestNetworkDevicesGeomapRequestType,
        response_format: GeomapBackendPointsRequestNetworkDevicesGeomapResponseFormat,
        style: Union[GeomapRequestStyle, UnsetType] = unset,
        text_formats: Union[List[TextFormattingRule], UnsetType] = unset,
        **kwargs,
    ):
        """
        Geomap Backend Points Request Network Devices Geomap.

        :param query: Geomap Backend Points Request Network Devices Geomap Query.
        :type query: GeomapBackendPointsRequestNetworkDevicesGeomapQuery

        :param request_type: Request type discriminator.
        :type request_type: GeomapBackendPointsRequestNetworkDevicesGeomapRequestType

        :param response_format: Response format for the request.
        :type response_format: GeomapBackendPointsRequestNetworkDevicesGeomapResponseFormat

        :param style: Geomap Request Style.
        :type style: GeomapRequestStyle, optional

        :param text_formats: Text formats.
        :type text_formats: [TextFormattingRule], optional
        """
        if style is not unset:
            kwargs["style"] = style
        if text_formats is not unset:
            kwargs["text_formats"] = text_formats
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
        self_.response_format = response_format
