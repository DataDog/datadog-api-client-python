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
    from datadog_api_client.v2.model.incident_status_incident_type_relationship import (
        IncidentStatusIncidentTypeRelationship,
    )


class IncidentStatusRelationshipsRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_status_incident_type_relationship import (
            IncidentStatusIncidentTypeRelationship,
        )

        return {
            "incident_type": (IncidentStatusIncidentTypeRelationship,),
        }

    attribute_map = {
        "incident_type": "incident_type",
    }

    def __init__(self_, incident_type: IncidentStatusIncidentTypeRelationship, **kwargs):
        """
        Relationships for creating an incident status.

        :param incident_type: Relationship to the incident type a status belongs to.
        :type incident_type: IncidentStatusIncidentTypeRelationship
        """
        super().__init__(kwargs)

        self_.incident_type = incident_type
