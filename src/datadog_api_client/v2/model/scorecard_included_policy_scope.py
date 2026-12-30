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
    from datadog_api_client.v2.model.scorecard_included_policy_scope_attributes import (
        ScorecardIncludedPolicyScopeAttributes,
    )
    from datadog_api_client.v2.model.scorecard_included_policy_scope_type import ScorecardIncludedPolicyScopeType


class ScorecardIncludedPolicyScope(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.scorecard_included_policy_scope_attributes import (
            ScorecardIncludedPolicyScopeAttributes,
        )
        from datadog_api_client.v2.model.scorecard_included_policy_scope_type import ScorecardIncludedPolicyScopeType

        return {
            "attributes": (ScorecardIncludedPolicyScopeAttributes,),
            "id": (str,),
            "type": (ScorecardIncludedPolicyScopeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: ScorecardIncludedPolicyScopeType,
        attributes: Union[ScorecardIncludedPolicyScopeAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        The entities a rule or campaign applies to. For a rule, it is returned on create and update when the rule has a scope, and with ``include=policy_scope`` on list.
        For a campaign, it is returned whenever the campaign has a scope. Its ID is the ID of the rule or campaign.

        :param attributes: Attributes of a policy scope.
        :type attributes: ScorecardIncludedPolicyScopeAttributes, optional

        :param id: The ID of the rule or campaign the scope belongs to.
        :type id: str

        :param type: The JSON:API type for a policy scope.
        :type type: ScorecardIncludedPolicyScopeType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
