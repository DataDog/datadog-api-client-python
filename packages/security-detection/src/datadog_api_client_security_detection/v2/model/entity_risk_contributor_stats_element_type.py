# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class EntityRiskContributorStatsElementType(ModelSimple):
    """
    The contributor type these statistics describe.

    :param value: Must be one of ["signals", "misconfigurations", "identity_risks"].
    :type value: str
    """

    allowed_values = {
        "signals",
        "misconfigurations",
        "identity_risks",
    }
    SIGNALS: ClassVar["EntityRiskContributorStatsElementType"]
    MISCONFIGURATIONS: ClassVar["EntityRiskContributorStatsElementType"]
    IDENTITY_RISKS: ClassVar["EntityRiskContributorStatsElementType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


EntityRiskContributorStatsElementType.SIGNALS = EntityRiskContributorStatsElementType("signals")
EntityRiskContributorStatsElementType.MISCONFIGURATIONS = EntityRiskContributorStatsElementType("misconfigurations")
EntityRiskContributorStatsElementType.IDENTITY_RISKS = EntityRiskContributorStatsElementType("identity_risks")
