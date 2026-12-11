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
    from datadog_api_client_multi_org.v2.model.org_group_relationship_to_one import OrgGroupRelationshipToOne


class OrgGroupMembershipCreateRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_multi_org.v2.model.org_group_relationship_to_one import OrgGroupRelationshipToOne

        return {
            "org_group": (OrgGroupRelationshipToOne,),
        }

    attribute_map = {
        "org_group": "org_group",
    }

    def __init__(self_, org_group: OrgGroupRelationshipToOne, **kwargs):
        """
        Relationships for adding organizations to an org group.

        :param org_group: Relationship to a single org group.
        :type org_group: OrgGroupRelationshipToOne
        """
        super().__init__(kwargs)

        self_.org_group = org_group
