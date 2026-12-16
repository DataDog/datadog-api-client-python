# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_postmortem_response_attributes import IncidentPostmortemResponseAttributes
    from datadog_api_client.v2.model.incident_postmortem_response_relationships import (
        IncidentPostmortemResponseRelationships,
    )
    from datadog_api_client.v2.model.incident_postmortem_type import IncidentPostmortemType


class IncidentPostmortemResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_postmortem_response_attributes import (
            IncidentPostmortemResponseAttributes,
        )
        from datadog_api_client.v2.model.incident_postmortem_response_relationships import (
            IncidentPostmortemResponseRelationships,
        )
        from datadog_api_client.v2.model.incident_postmortem_type import IncidentPostmortemType

        return {
            "attributes": (IncidentPostmortemResponseAttributes,),
            "id": (str,),
            "relationships": (IncidentPostmortemResponseRelationships,),
            "type": (IncidentPostmortemType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: IncidentPostmortemResponseAttributes,
        id: str,
        relationships: IncidentPostmortemResponseRelationships,
        type: IncidentPostmortemType,
        **kwargs,
    ):
        """
        Incident postmortem data in a response.

        :param attributes: Attributes of an incident postmortem.
        :type attributes: IncidentPostmortemResponseAttributes

        :param id: The ID of the postmortem.
        :type id: str

        :param relationships: Relationships of an incident postmortem.
        :type relationships: IncidentPostmortemResponseRelationships

        :param type: Incident postmortem resource type.
        :type type: IncidentPostmortemType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.relationships = relationships
        self_.type = type
