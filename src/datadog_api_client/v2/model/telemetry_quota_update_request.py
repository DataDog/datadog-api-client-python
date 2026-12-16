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
    from datadog_api_client.v2.model.telemetry_quota_update_data import TelemetryQuotaUpdateData


class TelemetryQuotaUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.telemetry_quota_update_data import TelemetryQuotaUpdateData

        return {
            "data": (TelemetryQuotaUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: TelemetryQuotaUpdateData, **kwargs):
        """
        A request to update a telemetry quota.

        :param data: The data of a telemetry quota update request.
        :type data: TelemetryQuotaUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
