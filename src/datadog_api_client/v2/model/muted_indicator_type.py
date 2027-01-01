# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MutedIndicatorType(ModelSimple):
    """
    Muted indicator resource type.

    :param value: If omitted defaults to "muted-indicator". Must be one of ["muted-indicator"].
    :type value: str
    """

    allowed_values = {
        "muted-indicator",
    }
    MUTED_INDICATOR: ClassVar["MutedIndicatorType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MutedIndicatorType.MUTED_INDICATOR = MutedIndicatorType("muted-indicator")
