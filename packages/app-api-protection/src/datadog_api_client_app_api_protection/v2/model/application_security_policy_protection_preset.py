# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ApplicationSecurityPolicyProtectionPreset(ModelSimple):
    """
    A protection preset, which makes a predefined set of Datadog-managed WAF rules blocking.

    :param value: Must be one of ["attack-tools", "rasp", "all-confidence-one"].
    :type value: str
    """

    allowed_values = {
        "attack-tools",
        "rasp",
        "all-confidence-one",
    }
    ATTACK_TOOLS: ClassVar["ApplicationSecurityPolicyProtectionPreset"]
    RASP: ClassVar["ApplicationSecurityPolicyProtectionPreset"]
    ALL_CONFIDENCE_ONE: ClassVar["ApplicationSecurityPolicyProtectionPreset"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ApplicationSecurityPolicyProtectionPreset.ATTACK_TOOLS = ApplicationSecurityPolicyProtectionPreset("attack-tools")
ApplicationSecurityPolicyProtectionPreset.RASP = ApplicationSecurityPolicyProtectionPreset("rasp")
ApplicationSecurityPolicyProtectionPreset.ALL_CONFIDENCE_ONE = ApplicationSecurityPolicyProtectionPreset(
    "all-confidence-one"
)
