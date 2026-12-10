# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringRuleHealthBatchGetRequestType(ModelSimple):
    """
    The batch rule health request resource type. The value is always `batch_get_rule_health_request`.

    :param value: If omitted defaults to "batch_get_rule_health_request". Must be one of ["batch_get_rule_health_request"].
    :type value: str
    """

    allowed_values = {
        "batch_get_rule_health_request",
    }
    BATCH_GET_RULE_HEALTH_REQUEST: ClassVar["SecurityMonitoringRuleHealthBatchGetRequestType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringRuleHealthBatchGetRequestType.BATCH_GET_RULE_HEALTH_REQUEST = (
    SecurityMonitoringRuleHealthBatchGetRequestType("batch_get_rule_health_request")
)
