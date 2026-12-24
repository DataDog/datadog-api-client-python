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
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_status_data_attributes_response import (
        IncidentStatusDataAttributesResponse,
    )
    from datadog_api_client.v2.model.incident_status_relationships_response import IncidentStatusRelationshipsResponse
    from datadog_api_client.v2.model.incident_status_type import IncidentStatusType


class IncidentStatusDataResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_status_data_attributes_response import (
            IncidentStatusDataAttributesResponse,
        )
        from datadog_api_client.v2.model.incident_status_relationships_response import (
            IncidentStatusRelationshipsResponse,
        )
        from datadog_api_client.v2.model.incident_status_type import IncidentStatusType

        return {
            "attributes": (IncidentStatusDataAttributesResponse,),
            "id": (UUID,),
            "relationships": (IncidentStatusRelationshipsResponse,),
            "type": (IncidentStatusType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: IncidentStatusDataAttributesResponse,
        id: UUID,
        type: IncidentStatusType,
        relationships: Union[IncidentStatusRelationshipsResponse, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for an incident status.

        :param attributes: Attributes of an incident status.
        :type attributes: IncidentStatusDataAttributesResponse

        :param id: The ID of the status.
        :type id: UUID

        :param relationships: Relationships of an incident status.
        :type relationships: IncidentStatusRelationshipsResponse, optional

        :param type: Incident status resource type.
        :type type: IncidentStatusType
        """
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
