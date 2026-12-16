# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RoutingRuleLowercaseTransformationType(ModelSimple):
    """
    Indicates that the transformation lowercases a Page text field.

    :param value: If omitted defaults to "lowercase". Must be one of ["lowercase"].
    :type value: str
    """

    allowed_values = {
        "lowercase",
    }
    LOWERCASE: ClassVar["RoutingRuleLowercaseTransformationType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RoutingRuleLowercaseTransformationType.LOWERCASE = RoutingRuleLowercaseTransformationType("lowercase")
