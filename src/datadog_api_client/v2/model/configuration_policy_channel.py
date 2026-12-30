# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ConfigurationPolicyChannel(ModelSimple):
    """
    The notification channel a responder must use to satisfy the configuration policy. `any` accepts every channel.

    :param value: Must be one of ["any", "sms", "email", "push", "voice"].
    :type value: str
    """

    allowed_values = {
        "any",
        "sms",
        "email",
        "push",
        "voice",
    }
    ANY: ClassVar["ConfigurationPolicyChannel"]
    SMS: ClassVar["ConfigurationPolicyChannel"]
    EMAIL: ClassVar["ConfigurationPolicyChannel"]
    PUSH: ClassVar["ConfigurationPolicyChannel"]
    VOICE: ClassVar["ConfigurationPolicyChannel"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ConfigurationPolicyChannel.ANY = ConfigurationPolicyChannel("any")
ConfigurationPolicyChannel.SMS = ConfigurationPolicyChannel("sms")
ConfigurationPolicyChannel.EMAIL = ConfigurationPolicyChannel("email")
ConfigurationPolicyChannel.PUSH = ConfigurationPolicyChannel("push")
ConfigurationPolicyChannel.VOICE = ConfigurationPolicyChannel("voice")
