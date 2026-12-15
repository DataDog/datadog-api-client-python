# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_incident_response.v2.model.routing_rule_relationships_policy_data import (
        RoutingRuleRelationshipsPolicyData,
    )


class RoutingRuleRelationshipsPolicy(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.routing_rule_relationships_policy_data import (
            RoutingRuleRelationshipsPolicyData,
        )

        return {
            "data": (RoutingRuleRelationshipsPolicyData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[RoutingRuleRelationshipsPolicyData, UnsetType] = unset, **kwargs):
        """
        Defines the relationship that links a routing rule to a policy.

        :param data: Represents the policy data reference, containing the policy's ID and resource type.
        :type data: RoutingRuleRelationshipsPolicyData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
