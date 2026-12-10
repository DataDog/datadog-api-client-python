# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentRuleActivationsBulkUpdateType(ModelSimple):
    """
    Resource type for bulk updating Bits Security Analyst detection rule activations.

    :param value: If omitted defaults to "rule_activations_bulk_update". Must be one of ["rule_activations_bulk_update"].
    :type value: str
    """

    allowed_values = {
        "rule_activations_bulk_update",
    }
    RULE_ACTIVATIONS_BULK_UPDATE: ClassVar["SecurityAgentRuleActivationsBulkUpdateType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentRuleActivationsBulkUpdateType.RULE_ACTIVATIONS_BULK_UPDATE = SecurityAgentRuleActivationsBulkUpdateType(
    "rule_activations_bulk_update"
)
