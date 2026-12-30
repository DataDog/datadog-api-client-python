# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ConfigurationPolicyUrgency(ModelSimple):
    """
    The page urgency the configuration policy applies to.

    :param value: Must be one of ["high", "low"].
    :type value: str
    """

    allowed_values = {
        "high",
        "low",
    }
    HIGH: ClassVar["ConfigurationPolicyUrgency"]
    LOW: ClassVar["ConfigurationPolicyUrgency"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ConfigurationPolicyUrgency.HIGH = ConfigurationPolicyUrgency("high")
ConfigurationPolicyUrgency.LOW = ConfigurationPolicyUrgency("low")
