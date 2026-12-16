# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RoutingRuleReplaceTransformationType(ModelSimple):
    """
    Indicates that the transformation replaces a Page text field.

    :param value: If omitted defaults to "replace". Must be one of ["replace"].
    :type value: str
    """

    allowed_values = {
        "replace",
    }
    REPLACE: ClassVar["RoutingRuleReplaceTransformationType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RoutingRuleReplaceTransformationType.REPLACE = RoutingRuleReplaceTransformationType("replace")
