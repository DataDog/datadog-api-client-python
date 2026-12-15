# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class RUMGeoIPProcessingAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "remove_geo": (bool,),
            "remove_ip": (bool,),
        }

    attribute_map = {
        "remove_geo": "remove_geo",
        "remove_ip": "remove_ip",
    }

    def __init__(self_, remove_geo: bool, remove_ip: bool, **kwargs):
        """
        The GeoIP processing configuration of a RUM application.

        :param remove_geo: If ``true`` , the geolocation attributes derived from the client IP are dropped from collected events.
        :type remove_geo: bool

        :param remove_ip: If ``true`` , the client IP is dropped from collected events.
        :type remove_ip: bool
        """
        super().__init__(kwargs)

        self_.remove_geo = remove_geo
        self_.remove_ip = remove_ip
