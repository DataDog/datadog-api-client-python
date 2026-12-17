# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class DeploymentGatesRuleInfraRootCauseType(ModelSimple):
    """
    The type identifier for an infrastructure root cause.

    :param value: If omitted defaults to "infra". Must be one of ["infra"].
    :type value: str
    """

    allowed_values = {
        "infra",
    }
    INFRA: ClassVar["DeploymentGatesRuleInfraRootCauseType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


DeploymentGatesRuleInfraRootCauseType.INFRA = DeploymentGatesRuleInfraRootCauseType("infra")
