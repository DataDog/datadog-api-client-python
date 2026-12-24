# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RumTargetSankeyQueryMode(ModelSimple):
    """
    Display or operating mode.

    :param value: If omitted defaults to "target". Must be one of ["target"].
    :type value: str
    """

    allowed_values = {
        "target",
    }
    TARGET: ClassVar["RumTargetSankeyQueryMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RumTargetSankeyQueryMode.TARGET = RumTargetSankeyQueryMode("target")
