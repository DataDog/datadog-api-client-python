# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class BetweenModeQueryCountingMethod(ModelSimple):
    """
    Between Mode Query Counting Method.

    :param value: Must be one of ["uniques", "totals"].
    :type value: str
    """

    allowed_values = {
        "uniques",
        "totals",
    }
    UNIQUES: ClassVar["BetweenModeQueryCountingMethod"]
    TOTALS: ClassVar["BetweenModeQueryCountingMethod"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


BetweenModeQueryCountingMethod.UNIQUES = BetweenModeQueryCountingMethod("uniques")
BetweenModeQueryCountingMethod.TOTALS = BetweenModeQueryCountingMethod("totals")
