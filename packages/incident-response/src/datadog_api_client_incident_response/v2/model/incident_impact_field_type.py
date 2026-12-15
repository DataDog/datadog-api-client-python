# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IncidentImpactFieldType(ModelSimple):
    """
    Impact field resource type.

    :param value: If omitted defaults to "impact_fields". Must be one of ["impact_fields"].
    :type value: str
    """

    allowed_values = {
        "impact_fields",
    }
    IMPACT_FIELDS: ClassVar["IncidentImpactFieldType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IncidentImpactFieldType.IMPACT_FIELDS = IncidentImpactFieldType("impact_fields")
