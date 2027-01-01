# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.scorecard_included_policy_scope_type import ScorecardIncludedPolicyScopeType


class CampaignRelationshipPolicyScopeData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.scorecard_included_policy_scope_type import ScorecardIncludedPolicyScopeType

        return {
            "id": (str,),
            "type": (ScorecardIncludedPolicyScopeType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: ScorecardIncludedPolicyScopeType, **kwargs):
        """
        A reference to a policy scope.

        :param id: The ID of the policy scope, which is the ID of the campaign.
        :type id: str

        :param type: The JSON:API type for a policy scope.
        :type type: ScorecardIncludedPolicyScopeType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
