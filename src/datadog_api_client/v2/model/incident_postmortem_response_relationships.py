# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.relationship_to_incident import RelationshipToIncident
    from datadog_api_client.v2.model.relationship_to_user import RelationshipToUser
    from datadog_api_client.v2.model.incident_postmortem_owner_responder_relationship import (
        IncidentPostmortemOwnerResponderRelationship,
    )
    from datadog_api_client.v2.model.nullable_relationship_to_user import NullableRelationshipToUser


class IncidentPostmortemResponseRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.relationship_to_incident import RelationshipToIncident
        from datadog_api_client.v2.model.relationship_to_user import RelationshipToUser
        from datadog_api_client.v2.model.incident_postmortem_owner_responder_relationship import (
            IncidentPostmortemOwnerResponderRelationship,
        )
        from datadog_api_client.v2.model.nullable_relationship_to_user import NullableRelationshipToUser

        return {
            "incident": (RelationshipToIncident,),
            "last_modified_by_user": (RelationshipToUser,),
            "postmortem_owner_responder": (IncidentPostmortemOwnerResponderRelationship,),
            "postmortem_owner_user": (NullableRelationshipToUser,),
        }

    attribute_map = {
        "incident": "incident",
        "last_modified_by_user": "last_modified_by_user",
        "postmortem_owner_responder": "postmortem_owner_responder",
        "postmortem_owner_user": "postmortem_owner_user",
    }

    def __init__(
        self_,
        incident: RelationshipToIncident,
        last_modified_by_user: RelationshipToUser,
        postmortem_owner_responder: IncidentPostmortemOwnerResponderRelationship,
        postmortem_owner_user: Union[NullableRelationshipToUser, none_type],
        **kwargs,
    ):
        """
        Relationships of an incident postmortem.

        :param incident: Relationship to incident.
        :type incident: RelationshipToIncident

        :param last_modified_by_user: Relationship to user.
        :type last_modified_by_user: RelationshipToUser

        :param postmortem_owner_responder: Relationship to the incident responder who owns the postmortem.
        :type postmortem_owner_responder: IncidentPostmortemOwnerResponderRelationship

        :param postmortem_owner_user: Relationship to user.
        :type postmortem_owner_user: NullableRelationshipToUser, none_type
        """
        super().__init__(kwargs)

        self_.incident = incident
        self_.last_modified_by_user = last_modified_by_user
        self_.postmortem_owner_responder = postmortem_owner_responder
        self_.postmortem_owner_user = postmortem_owner_user
