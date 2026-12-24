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
    from datadog_api_client.v2.model.relationship_to_user import RelationshipToUser
    from datadog_api_client.v2.model.incident_status_incident_type_relationship import (
        IncidentStatusIncidentTypeRelationship,
    )


class IncidentStatusRelationshipsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.relationship_to_user import RelationshipToUser
        from datadog_api_client.v2.model.incident_status_incident_type_relationship import (
            IncidentStatusIncidentTypeRelationship,
        )

        return {
            "created_by_user": (RelationshipToUser,),
            "incident_type": (IncidentStatusIncidentTypeRelationship,),
            "last_modified_by_user": (RelationshipToUser,),
        }

    attribute_map = {
        "created_by_user": "created_by_user",
        "incident_type": "incident_type",
        "last_modified_by_user": "last_modified_by_user",
    }

    def __init__(
        self_,
        created_by_user: Union[RelationshipToUser, UnsetType] = unset,
        incident_type: Union[IncidentStatusIncidentTypeRelationship, UnsetType] = unset,
        last_modified_by_user: Union[RelationshipToUser, UnsetType] = unset,
        **kwargs,
    ):
        """
        Relationships of an incident status.

        :param created_by_user: Relationship to user.
        :type created_by_user: RelationshipToUser, optional

        :param incident_type: Relationship to the incident type a status belongs to.
        :type incident_type: IncidentStatusIncidentTypeRelationship, optional

        :param last_modified_by_user: Relationship to user.
        :type last_modified_by_user: RelationshipToUser, optional
        """
        if created_by_user is not unset:
            kwargs["created_by_user"] = created_by_user
        if incident_type is not unset:
            kwargs["incident_type"] = incident_type
        if last_modified_by_user is not unset:
            kwargs["last_modified_by_user"] = last_modified_by_user
        super().__init__(kwargs)
