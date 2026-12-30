# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ConfigurationPolicyValidationType(ModelSimple):
    """
    Indicates that the resource is of type `configuration_policy_validations`.

    :param value: If omitted defaults to "configuration_policy_validations". Must be one of ["configuration_policy_validations"].
    :type value: str
    """

    allowed_values = {
        "configuration_policy_validations",
    }
    CONFIGURATION_POLICY_VALIDATIONS: ClassVar["ConfigurationPolicyValidationType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ConfigurationPolicyValidationType.CONFIGURATION_POLICY_VALIDATIONS = ConfigurationPolicyValidationType(
    "configuration_policy_validations"
)
