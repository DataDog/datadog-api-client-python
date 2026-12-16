# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.telemetry_quota_create_attributes import TelemetryQuotaCreateAttributes
    from datadog_api_client.v2.model.telemetry_quota_type import TelemetryQuotaType


class TelemetryQuotaCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.telemetry_quota_create_attributes import TelemetryQuotaCreateAttributes
        from datadog_api_client.v2.model.telemetry_quota_type import TelemetryQuotaType

        return {
            "attributes": (TelemetryQuotaCreateAttributes,),
            "type": (TelemetryQuotaType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: TelemetryQuotaCreateAttributes, type: TelemetryQuotaType, **kwargs):
        """
        The data of a telemetry quota creation request.

        :param attributes: The attributes of a new telemetry quota. To sample events, set both ``sampling_rate`` and
            ``sampling_threshold`` ; sampling isn't supported for ``metrics`` quotas.
        :type attributes: TelemetryQuotaCreateAttributes

        :param type: JSON:API resource type for a telemetry quota.
        :type type: TelemetryQuotaType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
