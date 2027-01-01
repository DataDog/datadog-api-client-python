# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RulePolicyType(ModelSimple):
    """
    How the rule is evaluated. `ddsql` evaluates the DDSQL query in `policy_definition`. `manual` takes its outcomes from a linked workflow or from the outcomes API, and must be sent without `policy_definition`.
        `policy_type` and `policy_definition` go together: send both for a `ddsql` rule, and an invalid query returns 400.
        On create, only `ddsql` is accepted. To create a manual rule, omit `policy_type` and `policy_definition`.
        On update, omitting both keeps the stored policy, and `manual` removes the DDSQL query.

    :param value: Must be one of ["ddsql", "manual"].
    :type value: str
    """

    allowed_values = {
        "ddsql",
        "manual",
    }
    DDSQL: ClassVar["RulePolicyType"]
    MANUAL: ClassVar["RulePolicyType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RulePolicyType.DDSQL = RulePolicyType("ddsql")
RulePolicyType.MANUAL = RulePolicyType("manual")
