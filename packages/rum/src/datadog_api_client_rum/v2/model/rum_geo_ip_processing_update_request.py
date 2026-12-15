# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_rum.v2.model.rum_geo_ip_processing_update_data import RUMGeoIPProcessingUpdateData


class RUMGeoIPProcessingUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_geo_ip_processing_update_data import RUMGeoIPProcessingUpdateData

        return {
            "data": (RUMGeoIPProcessingUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: RUMGeoIPProcessingUpdateData, **kwargs):
        """
        The GeoIP processing configuration update request body.

        :param data: The GeoIP processing configuration to set on a RUM application.
        :type data: RUMGeoIPProcessingUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
