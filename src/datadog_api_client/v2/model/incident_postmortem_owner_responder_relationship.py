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
    from datadog_api_client.v2.model.incident_postmortem_owner_responder_relationship_data import (
        IncidentPostmortemOwnerResponderRelationshipData,
    )


class IncidentPostmortemOwnerResponderRelationship(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_postmortem_owner_responder_relationship_data import (
            IncidentPostmortemOwnerResponderRelationshipData,
        )

        return {
            "data": (IncidentPostmortemOwnerResponderRelationshipData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[IncidentPostmortemOwnerResponderRelationshipData, none_type], **kwargs):
        """
        Relationship to the incident responder who owns the postmortem.

        :param data: The incident responder who owns the postmortem, or null when no owner is assigned.
        :type data: IncidentPostmortemOwnerResponderRelationshipData, none_type
        """
        super().__init__(kwargs)

        self_.data = data
