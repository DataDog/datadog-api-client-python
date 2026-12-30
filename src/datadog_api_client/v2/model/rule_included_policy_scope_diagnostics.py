# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.rule_included_policy_scope_diagnostics_attributes import (
        RuleIncludedPolicyScopeDiagnosticsAttributes,
    )
    from datadog_api_client.v2.model.rule_included_policy_scope_diagnostics_type import (
        RuleIncludedPolicyScopeDiagnosticsType,
    )


class RuleIncludedPolicyScopeDiagnostics(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_included_policy_scope_diagnostics_attributes import (
            RuleIncludedPolicyScopeDiagnosticsAttributes,
        )
        from datadog_api_client.v2.model.rule_included_policy_scope_diagnostics_type import (
            RuleIncludedPolicyScopeDiagnosticsType,
        )

        return {
            "attributes": (RuleIncludedPolicyScopeDiagnosticsAttributes,),
            "id": (str,),
            "type": (RuleIncludedPolicyScopeDiagnosticsType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: RuleIncludedPolicyScopeDiagnosticsType,
        attributes: Union[RuleIncludedPolicyScopeDiagnosticsAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        Parts of a rule's legacy ``scope_query`` that its ``policy_scope`` cannot express, returned with ``include=policy_scope_diagnostics``.
        Returned only for rules that have such parts. Its ID is the ID of the rule.

        :param attributes: Attributes of rule policy scope diagnostics.
        :type attributes: RuleIncludedPolicyScopeDiagnosticsAttributes, optional

        :param id: The unique ID for a scorecard rule.
        :type id: str

        :param type: The JSON:API type for rule policy scope diagnostics.
        :type type: RuleIncludedPolicyScopeDiagnosticsType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
