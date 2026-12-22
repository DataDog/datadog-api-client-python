# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SignalGroupingStrategiesType(ModelSimple):
    """
    The signal grouping strategy resource type.

    :param value: If omitted defaults to "signal_grouping_strategies". Must be one of ["signal_grouping_strategies"].
    :type value: str
    """

    allowed_values = {
        "signal_grouping_strategies",
    }
    SIGNAL_GROUPING_STRATEGIES: ClassVar["SignalGroupingStrategiesType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SignalGroupingStrategiesType.SIGNAL_GROUPING_STRATEGIES = SignalGroupingStrategiesType("signal_grouping_strategies")
