# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityMonitoringScheduledRuleExecutionCount(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "failures": (int,),
            "total": (int,),
        }

    attribute_map = {
        "failures": "failures",
        "total": "total",
    }

    def __init__(self_, failures: int, total: int, **kwargs):
        """
        Recorded execution outcomes on the current compatible version for today and the previous 13 UTC dates.

        :param failures: The number of executions recorded as failed.
        :type failures: int

        :param total: The total number of recorded execution outcomes.
        :type total: int
        """
        super().__init__(kwargs)

        self_.failures = failures
        self_.total = total
