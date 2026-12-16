# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.telemetry_quota_attributes import TelemetryQuotaAttributes
    from datadog_api_client.v2.model.telemetry_quota_type import TelemetryQuotaType


class TelemetryQuotaData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.telemetry_quota_attributes import TelemetryQuotaAttributes
        from datadog_api_client.v2.model.telemetry_quota_type import TelemetryQuotaType

        return {
            "attributes": (TelemetryQuotaAttributes,),
            "id": (UUID,),
            "type": (TelemetryQuotaType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: TelemetryQuotaAttributes, id: UUID, type: TelemetryQuotaType, **kwargs):
        """
        A telemetry quota resource.

        :param attributes: The attributes of a telemetry quota.
        :type attributes: TelemetryQuotaAttributes

        :param id: The unique identifier of the telemetry quota.
        :type id: UUID

        :param type: JSON:API resource type for a telemetry quota.
        :type type: TelemetryQuotaType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
