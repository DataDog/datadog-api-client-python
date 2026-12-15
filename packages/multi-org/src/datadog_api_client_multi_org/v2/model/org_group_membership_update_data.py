# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_multi_org.v2.model.org_group_membership_update_relationships import (
        OrgGroupMembershipUpdateRelationships,
    )
    from datadog_api_client_multi_org.v2.model.org_group_membership_type import OrgGroupMembershipType


class OrgGroupMembershipUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_multi_org.v2.model.org_group_membership_update_relationships import (
            OrgGroupMembershipUpdateRelationships,
        )
        from datadog_api_client_multi_org.v2.model.org_group_membership_type import OrgGroupMembershipType

        return {
            "id": (UUID,),
            "relationships": (OrgGroupMembershipUpdateRelationships,),
            "type": (OrgGroupMembershipType,),
        }

    attribute_map = {
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_, id: UUID, relationships: OrgGroupMembershipUpdateRelationships, type: OrgGroupMembershipType, **kwargs
    ):
        """
        Data for updating an org group membership.

        :param id: The ID of the membership.
        :type id: UUID

        :param relationships: Relationships for updating a membership.
        :type relationships: OrgGroupMembershipUpdateRelationships

        :param type: Org group memberships resource type.
        :type type: OrgGroupMembershipType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.relationships = relationships
        self_.type = type
