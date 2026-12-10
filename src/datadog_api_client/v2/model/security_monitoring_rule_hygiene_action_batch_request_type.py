# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringRuleHygieneActionBatchRequestType(ModelSimple):
    """
    The batch hygiene action request resource type. The value is always `batch_rule_hygiene_action_request`.

    :param value: If omitted defaults to "batch_rule_hygiene_action_request". Must be one of ["batch_rule_hygiene_action_request"].
    :type value: str
    """

    allowed_values = {
        "batch_rule_hygiene_action_request",
    }
    BATCH_RULE_HYGIENE_ACTION_REQUEST: ClassVar["SecurityMonitoringRuleHygieneActionBatchRequestType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringRuleHygieneActionBatchRequestType.BATCH_RULE_HYGIENE_ACTION_REQUEST = (
    SecurityMonitoringRuleHygieneActionBatchRequestType("batch_rule_hygiene_action_request")
)
