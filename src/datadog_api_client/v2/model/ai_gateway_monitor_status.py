# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AiGatewayMonitorStatus(ModelSimple):
    """
    Result of the last attempt to sync the Datadog monitor with this rule. `rejected` means Datadog refused the change, for example because of the organization's monitor tag policy, so the monitor doesn't reflect the latest saved rule. Saving the rule again retries the sync. Absent until the first attempt is recorded.

    :param value: Must be one of ["ok", "rejected"].
    :type value: str
    """

    allowed_values = {
        "ok",
        "rejected",
    }
    OK: ClassVar["AiGatewayMonitorStatus"]
    REJECTED: ClassVar["AiGatewayMonitorStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AiGatewayMonitorStatus.OK = AiGatewayMonitorStatus("ok")
AiGatewayMonitorStatus.REJECTED = AiGatewayMonitorStatus("rejected")
