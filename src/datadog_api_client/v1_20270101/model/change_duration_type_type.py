# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ChangeDurationTypeType(ModelSimple):
    """
    Type discriminator.

    :param value: Must be one of ["previous_timeframe", "previous_day", "previous_week", "previous_month"].
    :type value: str
    """

    allowed_values = {
        "previous_timeframe",
        "previous_day",
        "previous_week",
        "previous_month",
    }
    PREVIOUS_TIMEFRAME: ClassVar["ChangeDurationTypeType"]
    PREVIOUS_DAY: ClassVar["ChangeDurationTypeType"]
    PREVIOUS_WEEK: ClassVar["ChangeDurationTypeType"]
    PREVIOUS_MONTH: ClassVar["ChangeDurationTypeType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ChangeDurationTypeType.PREVIOUS_TIMEFRAME = ChangeDurationTypeType("previous_timeframe")
ChangeDurationTypeType.PREVIOUS_DAY = ChangeDurationTypeType("previous_day")
ChangeDurationTypeType.PREVIOUS_WEEK = ChangeDurationTypeType("previous_week")
ChangeDurationTypeType.PREVIOUS_MONTH = ChangeDurationTypeType("previous_month")
