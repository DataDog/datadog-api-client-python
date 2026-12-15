# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class EntityRiskContributorType(ModelSimple):
    """
    The contributor type.

    :param value: Must be one of ["detection_rule", "misconfiguration", "identity_risk"].
    :type value: str
    """

    allowed_values = {
        "detection_rule",
        "misconfiguration",
        "identity_risk",
    }
    DETECTION_RULE: ClassVar["EntityRiskContributorType"]
    MISCONFIGURATION: ClassVar["EntityRiskContributorType"]
    IDENTITY_RISK: ClassVar["EntityRiskContributorType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


EntityRiskContributorType.DETECTION_RULE = EntityRiskContributorType("detection_rule")
EntityRiskContributorType.MISCONFIGURATION = EntityRiskContributorType("misconfiguration")
EntityRiskContributorType.IDENTITY_RISK = EntityRiskContributorType("identity_risk")
