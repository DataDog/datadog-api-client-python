# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ConfigurationPolicyViolationGroupType(ModelSimple):
    """
    Indicates that the resource is of type `configuration_policy_violation_groups`.

    :param value: If omitted defaults to "configuration_policy_violation_groups". Must be one of ["configuration_policy_violation_groups"].
    :type value: str
    """

    allowed_values = {
        "configuration_policy_violation_groups",
    }
    CONFIGURATION_POLICY_VIOLATION_GROUPS: ClassVar["ConfigurationPolicyViolationGroupType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ConfigurationPolicyViolationGroupType.CONFIGURATION_POLICY_VIOLATION_GROUPS = ConfigurationPolicyViolationGroupType(
    "configuration_policy_violation_groups"
)
