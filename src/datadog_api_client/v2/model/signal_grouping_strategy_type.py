# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SignalGroupingStrategyType(ModelSimple):
    """
    The source of a signal grouping strategy.

    :param value: Must be one of ["system_defined", "user_defined"].
    :type value: str
    """

    allowed_values = {
        "system_defined",
        "user_defined",
    }
    SYSTEM_DEFINED: ClassVar["SignalGroupingStrategyType"]
    USER_DEFINED: ClassVar["SignalGroupingStrategyType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SignalGroupingStrategyType.SYSTEM_DEFINED = SignalGroupingStrategyType("system_defined")
SignalGroupingStrategyType.USER_DEFINED = SignalGroupingStrategyType("user_defined")
