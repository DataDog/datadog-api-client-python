# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ConfigurationPolicyPolicyType(ModelSimple):
    """
    The kind of requirement the configuration policy enforces. `notification_profile` checks responders' notification rules.

    :param value: If omitted defaults to "notification_profile". Must be one of ["notification_profile"].
    :type value: str
    """

    allowed_values = {
        "notification_profile",
    }
    NOTIFICATION_PROFILE: ClassVar["ConfigurationPolicyPolicyType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ConfigurationPolicyPolicyType.NOTIFICATION_PROFILE = ConfigurationPolicyPolicyType("notification_profile")
