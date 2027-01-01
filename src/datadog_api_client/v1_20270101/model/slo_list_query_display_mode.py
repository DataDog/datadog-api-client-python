# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SloListQueryDisplayMode(ModelSimple):
    """
    Slo List Query Display Mode.

    :param value: Must be one of ["numeric", "icons"].
    :type value: str
    """

    allowed_values = {
        "numeric",
        "icons",
    }
    NUMERIC: ClassVar["SloListQueryDisplayMode"]
    ICONS: ClassVar["SloListQueryDisplayMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SloListQueryDisplayMode.NUMERIC = SloListQueryDisplayMode("numeric")
SloListQueryDisplayMode.ICONS = SloListQueryDisplayMode("icons")
