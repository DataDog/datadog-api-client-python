# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_multi_org.v2.model.org_group_policy_create_attributes import OrgGroupPolicyCreateAttributes
    from datadog_api_client_multi_org.v2.model.org_group_policy_create_relationships import (
        OrgGroupPolicyCreateRelationships,
    )
    from datadog_api_client_multi_org.v2.model.org_group_policy_type import OrgGroupPolicyType


class OrgGroupPolicyCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_multi_org.v2.model.org_group_policy_create_attributes import (
            OrgGroupPolicyCreateAttributes,
        )
        from datadog_api_client_multi_org.v2.model.org_group_policy_create_relationships import (
            OrgGroupPolicyCreateRelationships,
        )
        from datadog_api_client_multi_org.v2.model.org_group_policy_type import OrgGroupPolicyType

        return {
            "attributes": (OrgGroupPolicyCreateAttributes,),
            "relationships": (OrgGroupPolicyCreateRelationships,),
            "type": (OrgGroupPolicyType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: OrgGroupPolicyCreateAttributes,
        relationships: OrgGroupPolicyCreateRelationships,
        type: OrgGroupPolicyType,
        **kwargs,
    ):
        """
        Data for creating an org group policy.

        :param attributes: Attributes for creating an org group policy. If ``policy_type`` is not provided, it defaults to ``org_config``. ``enforcement_tier`` is optional; if not provided, the resulting value depends on ``policy_type`` and is otherwise unspecified.
        :type attributes: OrgGroupPolicyCreateAttributes

        :param relationships: Relationships for creating a policy.
        :type relationships: OrgGroupPolicyCreateRelationships

        :param type: Org group policies resource type.
        :type type: OrgGroupPolicyType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.relationships = relationships
        self_.type = type
