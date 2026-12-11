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
    from datadog_api_client_account_management.v2.model.org_authorized_client_attributes import (
        OrgAuthorizedClientAttributes,
    )
    from datadog_api_client_account_management.v2.model.org_authorized_client_relationships import (
        OrgAuthorizedClientRelationships,
    )
    from datadog_api_client_account_management.v2.model.org_authorized_client_type import OrgAuthorizedClientType


class OrgAuthorizedClientData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.org_authorized_client_attributes import (
            OrgAuthorizedClientAttributes,
        )
        from datadog_api_client_account_management.v2.model.org_authorized_client_relationships import (
            OrgAuthorizedClientRelationships,
        )
        from datadog_api_client_account_management.v2.model.org_authorized_client_type import OrgAuthorizedClientType

        return {
            "attributes": (OrgAuthorizedClientAttributes,),
            "id": (str,),
            "relationships": (OrgAuthorizedClientRelationships,),
            "type": (OrgAuthorizedClientType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: OrgAuthorizedClientAttributes,
        id: str,
        relationships: OrgAuthorizedClientRelationships,
        type: OrgAuthorizedClientType,
        **kwargs,
    ):
        """
        Data object representing an org authorized client.

        :param attributes: Attributes of an org authorized client.
        :type attributes: OrgAuthorizedClientAttributes

        :param id: The unique identifier of the org authorized client.
        :type id: str

        :param relationships: Relationships for an org authorized client.
        :type relationships: OrgAuthorizedClientRelationships

        :param type: The resource type for org authorized clients.
        :type type: OrgAuthorizedClientType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.relationships = relationships
        self_.type = type
