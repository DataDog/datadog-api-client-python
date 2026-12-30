# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RuleIncludedExecutionStateType(ModelSimple):
    """
    The JSON:API type for a rule execution state.

    :param value: If omitted defaults to "execution_state". Must be one of ["execution_state"].
    :type value: str
    """

    allowed_values = {
        "execution_state",
    }
    EXECUTION_STATE: ClassVar["RuleIncludedExecutionStateType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RuleIncludedExecutionStateType.EXECUTION_STATE = RuleIncludedExecutionStateType("execution_state")
