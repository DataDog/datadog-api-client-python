# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.telemetry_quota_data import TelemetryQuotaData


class TelemetryQuotasResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.telemetry_quota_data import TelemetryQuotaData

        return {
            "data": ([TelemetryQuotaData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[TelemetryQuotaData], **kwargs):
        """
        A list of telemetry quotas.

        :param data: An array of telemetry quota resources.
        :type data: [TelemetryQuotaData]
        """
        super().__init__(kwargs)

        self_.data = data
