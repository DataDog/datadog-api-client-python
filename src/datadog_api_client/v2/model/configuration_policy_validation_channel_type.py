# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ConfigurationPolicyValidationChannelType(ModelSimple):
    """
    The channel type of the notification rule being validated.

    :param value: Must be one of ["sms", "email", "push", "voice"].
    :type value: str
    """

    allowed_values = {
        "sms",
        "email",
        "push",
        "voice",
    }
    SMS: ClassVar["ConfigurationPolicyValidationChannelType"]
    EMAIL: ClassVar["ConfigurationPolicyValidationChannelType"]
    PUSH: ClassVar["ConfigurationPolicyValidationChannelType"]
    VOICE: ClassVar["ConfigurationPolicyValidationChannelType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ConfigurationPolicyValidationChannelType.SMS = ConfigurationPolicyValidationChannelType("sms")
ConfigurationPolicyValidationChannelType.EMAIL = ConfigurationPolicyValidationChannelType("email")
ConfigurationPolicyValidationChannelType.PUSH = ConfigurationPolicyValidationChannelType("push")
ConfigurationPolicyValidationChannelType.VOICE = ConfigurationPolicyValidationChannelType("voice")
