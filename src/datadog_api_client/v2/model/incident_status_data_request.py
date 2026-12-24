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
    from datadog_api_client.v2.model.incident_status_data_attributes_request import IncidentStatusDataAttributesRequest
    from datadog_api_client.v2.model.incident_status_relationships_request import IncidentStatusRelationshipsRequest
    from datadog_api_client.v2.model.incident_status_type import IncidentStatusType


class IncidentStatusDataRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_status_data_attributes_request import (
            IncidentStatusDataAttributesRequest,
        )
        from datadog_api_client.v2.model.incident_status_relationships_request import IncidentStatusRelationshipsRequest
        from datadog_api_client.v2.model.incident_status_type import IncidentStatusType

        return {
            "attributes": (IncidentStatusDataAttributesRequest,),
            "relationships": (IncidentStatusRelationshipsRequest,),
            "type": (IncidentStatusType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: IncidentStatusDataAttributesRequest,
        relationships: IncidentStatusRelationshipsRequest,
        type: IncidentStatusType,
        **kwargs,
    ):
        """
        Data for creating an incident status.

        :param attributes: Attributes for creating an incident status.
        :type attributes: IncidentStatusDataAttributesRequest

        :param relationships: Relationships for creating an incident status.
        :type relationships: IncidentStatusRelationshipsRequest

        :param type: Incident status resource type.
        :type type: IncidentStatusType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.relationships = relationships
        self_.type = type
