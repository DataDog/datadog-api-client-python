# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class EntityRiskContributorsType(ModelSimple):
    """
    Resource type.

    :param value: If omitted defaults to "entity_risk_contributors". Must be one of ["entity_risk_contributors"].
    :type value: str
    """

    allowed_values = {
        "entity_risk_contributors",
    }
    ENTITY_RISK_CONTRIBUTORS: ClassVar["EntityRiskContributorsType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


EntityRiskContributorsType.ENTITY_RISK_CONTRIBUTORS = EntityRiskContributorsType("entity_risk_contributors")
