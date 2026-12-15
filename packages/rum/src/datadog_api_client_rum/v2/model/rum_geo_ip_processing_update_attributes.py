# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class RUMGeoIPProcessingUpdateAttributes(ModelNormal):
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

    def __init__(
        self_, remove_geo: Union[bool, UnsetType] = unset, remove_ip: Union[bool, UnsetType] = unset, **kwargs
    ):
        """
        The GeoIP processing attributes to change. Omitted attributes are left unchanged.

        :param remove_geo: If ``true`` , the geolocation attributes derived from the client IP are dropped from collected events.
        :type remove_geo: bool, optional

        :param remove_ip: If ``true`` , the client IP is dropped from collected events.
        :type remove_ip: bool, optional
        """
        if remove_geo is not unset:
            kwargs["remove_geo"] = remove_geo
        if remove_ip is not unset:
            kwargs["remove_ip"] = remove_ip
        super().__init__(kwargs)
