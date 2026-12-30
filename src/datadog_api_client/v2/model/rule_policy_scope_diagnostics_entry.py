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
    from datadog_api_client.v2.model.rule_policy_scope_diagnostics_term import RulePolicyScopeDiagnosticsTerm


class RulePolicyScopeDiagnosticsEntry(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_policy_scope_diagnostics_term import RulePolicyScopeDiagnosticsTerm

        return {
            "dropped_fields": ([RulePolicyScopeDiagnosticsTerm],),
            "kind": (str,),
            "unsupported_nodes": ([RulePolicyScopeDiagnosticsTerm],),
        }

    attribute_map = {
        "dropped_fields": "dropped_fields",
        "kind": "kind",
        "unsupported_nodes": "unsupported_nodes",
    }

    def __init__(
        self_,
        dropped_fields: List[RulePolicyScopeDiagnosticsTerm],
        kind: str,
        unsupported_nodes: Union[List[RulePolicyScopeDiagnosticsTerm], UnsetType] = unset,
        **kwargs,
    ):
        """
        The parts of the scope of one entity kind that the policy scope cannot express.

        :param dropped_fields: Query terms that the policy scope drops.
        :type dropped_fields: [RulePolicyScopeDiagnosticsTerm]

        :param kind: The entity kind.
        :type kind: str

        :param unsupported_nodes: Query terms that the policy scope cannot model, such as comparisons or ranges.
        :type unsupported_nodes: [RulePolicyScopeDiagnosticsTerm], optional
        """
        if unsupported_nodes is not unset:
            kwargs["unsupported_nodes"] = unsupported_nodes
        super().__init__(kwargs)

        self_.dropped_fields = dropped_fields
        self_.kind = kind
