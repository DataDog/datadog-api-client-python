# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class GeomapBackendPointsRequest(ModelComposed):
    def __init__(self, **kwargs):
        """
        Geomap Backend Points Request.

        :param columns: Columns to display.
        :type columns: [ListStreamColumn]

        :param conditional_formats: Threshold (numeric) conditional formatting rules may be used by the regions layer or the points layer.
        :type conditional_formats: [ThresholdFormattingRule], optional

        :param query: Logs Stream Query.
        :type query: LogsStreamQuery

        :param response_format: Event list response format discriminator.
        :type response_format: ListStreamResponseFormat

        :param style: Geomap Request Style.
        :type style: GeomapRequestStyle, optional

        :param text_formats: Text formatting rules may be used by the points layer.
        :type text_formats: [TextFormattingRule], optional

        :param request_type: Request type discriminator.
        :type request_type: GeomapBackendPointsRequestNetworkDevicesGeomapRequestType

        :param limit: Limit.
        :type limit: float, optional

        :param projection: Geomap Points Projection.
        :type projection: GeomapPointsProjection
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v1_20270101.model.geomap_backend_points_request_variant1 import (
            GeomapBackendPointsRequestVariant1,
        )
        from datadog_api_client.v1_20270101.model.geomap_backend_points_request_variant2 import (
            GeomapBackendPointsRequestVariant2,
        )
        from datadog_api_client.v1_20270101.model.geomap_backend_points_request_variant3 import (
            GeomapBackendPointsRequestVariant3,
        )
        from datadog_api_client.v1_20270101.model.geomap_backend_points_request_network_devices_geomap import (
            GeomapBackendPointsRequestNetworkDevicesGeomap,
        )
        from datadog_api_client.v1_20270101.model.geomap_backend_points_request_data_projection import (
            GeomapBackendPointsRequestDataProjection,
        )

        return {
            "oneOf": [
                GeomapBackendPointsRequestVariant1,
                GeomapBackendPointsRequestVariant2,
                GeomapBackendPointsRequestVariant3,
                GeomapBackendPointsRequestNetworkDevicesGeomap,
                GeomapBackendPointsRequestDataProjection,
            ],
        }
