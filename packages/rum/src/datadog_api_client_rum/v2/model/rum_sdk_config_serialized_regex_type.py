# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RumSdkConfigSerializedRegexType(ModelSimple):
    """
    The type identifier for a serialized regex. Always `regex`.

    :param value: If omitted defaults to "regex". Must be one of ["regex"].
    :type value: str
    """

    allowed_values = {
        "regex",
    }
    REGEX: ClassVar["RumSdkConfigSerializedRegexType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RumSdkConfigSerializedRegexType.REGEX = RumSdkConfigSerializedRegexType("regex")
