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
    from datadog_api_client.v2.model.campaign_relationship_policy_scope_data import CampaignRelationshipPolicyScopeData


class CampaignRelationshipPolicyScope(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.campaign_relationship_policy_scope_data import (
            CampaignRelationshipPolicyScopeData,
        )

        return {
            "data": (CampaignRelationshipPolicyScopeData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CampaignRelationshipPolicyScopeData, **kwargs):
        """
        The policy scope of the campaign, set when the campaign has a scope. The resource is in ``included``.

        :param data: A reference to a policy scope.
        :type data: CampaignRelationshipPolicyScopeData
        """
        super().__init__(kwargs)

        self_.data = data
