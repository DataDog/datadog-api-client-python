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
    from datadog_api_client_multi_org.v2.model.org_connection_org_relationship_data import (
        OrgConnectionOrgRelationshipData,
    )


class OrgConnectionOrgRelationship(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_multi_org.v2.model.org_connection_org_relationship_data import (
            OrgConnectionOrgRelationshipData,
        )

        return {
            "data": (OrgConnectionOrgRelationshipData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[OrgConnectionOrgRelationshipData, UnsetType] = unset, **kwargs):
        """
        Org relationship.

        :param data: The definition of ``OrgConnectionOrgRelationshipData`` object.
        :type data: OrgConnectionOrgRelationshipData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
