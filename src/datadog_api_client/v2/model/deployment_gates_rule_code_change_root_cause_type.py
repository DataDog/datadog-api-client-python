# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class DeploymentGatesRuleCodeChangeRootCauseType(ModelSimple):
    """
    The type identifier for a code change root cause.

    :param value: If omitted defaults to "code_change". Must be one of ["code_change"].
    :type value: str
    """

    allowed_values = {
        "code_change",
    }
    CODE_CHANGE: ClassVar["DeploymentGatesRuleCodeChangeRootCauseType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


DeploymentGatesRuleCodeChangeRootCauseType.CODE_CHANGE = DeploymentGatesRuleCodeChangeRootCauseType("code_change")
