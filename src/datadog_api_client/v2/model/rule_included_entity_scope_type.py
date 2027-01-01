# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RuleIncludedEntityScopeType(ModelSimple):
    """
    The JSON:API type for a legacy rule scope.

    :param value: If omitted defaults to "entity-scope". Must be one of ["entity-scope"].
    :type value: str
    """

    allowed_values = {
        "entity-scope",
    }
    ENTITY_SCOPE: ClassVar["RuleIncludedEntityScopeType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RuleIncludedEntityScopeType.ENTITY_SCOPE = RuleIncludedEntityScopeType("entity-scope")
