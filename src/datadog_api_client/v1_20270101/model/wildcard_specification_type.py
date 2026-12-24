# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class WildcardSpecificationType(ModelSimple):
    """
    Specification format for a Wildcard widget (`vega` or `vega-lite`).
        - `vega-lite` is concise and recommended for most visualizations.
        - `vega` provides lower-level grammar control.

    :param value: Must be one of ["vega", "vega-lite"].
    :type value: str
    """

    allowed_values = {
        "vega",
        "vega-lite",
    }
    VEGA: ClassVar["WildcardSpecificationType"]
    VEGA_LITE: ClassVar["WildcardSpecificationType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


WildcardSpecificationType.VEGA = WildcardSpecificationType("vega")
WildcardSpecificationType.VEGA_LITE = WildcardSpecificationType("vega-lite")
