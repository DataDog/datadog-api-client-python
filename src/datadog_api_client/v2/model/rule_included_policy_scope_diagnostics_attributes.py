# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.rule_policy_scope_diagnostics_entry import RulePolicyScopeDiagnosticsEntry


class RuleIncludedPolicyScopeDiagnosticsAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_policy_scope_diagnostics_entry import RulePolicyScopeDiagnosticsEntry

        return {
            "scopes": ([RulePolicyScopeDiagnosticsEntry],),
        }

    attribute_map = {
        "scopes": "scopes",
    }

    def __init__(self_, scopes: Union[List[RulePolicyScopeDiagnosticsEntry], UnsetType] = unset, **kwargs):
        """
        Attributes of rule policy scope diagnostics.

        :param scopes: One entry per entity kind that lost part of its scope.
        :type scopes: [RulePolicyScopeDiagnosticsEntry], optional
        """
        if scopes is not unset:
            kwargs["scopes"] = scopes
        super().__init__(kwargs)
