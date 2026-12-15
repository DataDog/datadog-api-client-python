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
    from datadog_api_client_multi_org.v2.model.org_group_membership_data import OrgGroupMembershipData


class OrgGroupMembershipResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_multi_org.v2.model.org_group_membership_data import OrgGroupMembershipData

        return {
            "data": (OrgGroupMembershipData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: OrgGroupMembershipData, **kwargs):
        """
        Response containing a single org group membership.

        :param data: An org group membership resource.
        :type data: OrgGroupMembershipData
        """
        super().__init__(kwargs)

        self_.data = data
