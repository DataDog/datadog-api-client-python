# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GeomapBackendPointsRequestNetworkDevicesGeomapRequestType(ModelSimple):
    """
    Request type discriminator.

    :param value: If omitted defaults to "network_devices_geomap". Must be one of ["network_devices_geomap"].
    :type value: str
    """

    allowed_values = {
        "network_devices_geomap",
    }
    NETWORK_DEVICES_GEOMAP: ClassVar["GeomapBackendPointsRequestNetworkDevicesGeomapRequestType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GeomapBackendPointsRequestNetworkDevicesGeomapRequestType.NETWORK_DEVICES_GEOMAP = (
    GeomapBackendPointsRequestNetworkDevicesGeomapRequestType("network_devices_geomap")
)
