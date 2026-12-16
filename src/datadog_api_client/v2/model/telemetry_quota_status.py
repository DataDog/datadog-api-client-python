# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TelemetryQuotaStatus(ModelSimple):
    """
    The current enforcement status of the quota.
        - `ok`: no notification threshold has been crossed.
        - `notified`: a notification threshold has been crossed, but events aren't being limited.
        - `quota_met`: usage has reached the limit, but no sampling or dropping applies yet.
        - `sampling`: the quota is sampling events.
        - `dropping`: the quota is dropping events.
        - `disabled`: the quota isn't enabled.

    :param value: Must be one of ["ok", "notified", "quota_met", "sampling", "dropping", "disabled"].
    :type value: str
    """

    allowed_values = {
        "ok",
        "notified",
        "quota_met",
        "sampling",
        "dropping",
        "disabled",
    }
    OK: ClassVar["TelemetryQuotaStatus"]
    NOTIFIED: ClassVar["TelemetryQuotaStatus"]
    QUOTA_MET: ClassVar["TelemetryQuotaStatus"]
    SAMPLING: ClassVar["TelemetryQuotaStatus"]
    DROPPING: ClassVar["TelemetryQuotaStatus"]
    DISABLED: ClassVar["TelemetryQuotaStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TelemetryQuotaStatus.OK = TelemetryQuotaStatus("ok")
TelemetryQuotaStatus.NOTIFIED = TelemetryQuotaStatus("notified")
TelemetryQuotaStatus.QUOTA_MET = TelemetryQuotaStatus("quota_met")
TelemetryQuotaStatus.SAMPLING = TelemetryQuotaStatus("sampling")
TelemetryQuotaStatus.DROPPING = TelemetryQuotaStatus("dropping")
TelemetryQuotaStatus.DISABLED = TelemetryQuotaStatus("disabled")
