# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_rum.v2.model.rum_geo_ip_processing_update_attributes import (
        RUMGeoIPProcessingUpdateAttributes,
    )
    from datadog_api_client_rum.v2.model.rum_geo_ip_processing_type import RUMGeoIPProcessingType


class RUMGeoIPProcessingUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_geo_ip_processing_update_attributes import (
            RUMGeoIPProcessingUpdateAttributes,
        )
        from datadog_api_client_rum.v2.model.rum_geo_ip_processing_type import RUMGeoIPProcessingType

        return {
            "attributes": (RUMGeoIPProcessingUpdateAttributes,),
            "id": (UUID,),
            "type": (RUMGeoIPProcessingType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: RUMGeoIPProcessingUpdateAttributes, id: UUID, type: RUMGeoIPProcessingType, **kwargs
    ):
        """
        The GeoIP processing configuration to set on a RUM application.

        :param attributes: The GeoIP processing attributes to change. Omitted attributes are left unchanged.
        :type attributes: RUMGeoIPProcessingUpdateAttributes

        :param id: The RUM application ID. Must match the ``app_id`` path parameter.
        :type id: UUID

        :param type: The resource type. The value must be ``rum_geoip_processing``.
        :type type: RUMGeoIPProcessingType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
