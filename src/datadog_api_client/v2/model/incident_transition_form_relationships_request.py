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
    from datadog_api_client.v2.model.incident_transition_form_incident_type_relationship import (
        IncidentTransitionFormIncidentTypeRelationship,
    )


class IncidentTransitionFormRelationshipsRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_transition_form_incident_type_relationship import (
            IncidentTransitionFormIncidentTypeRelationship,
        )

        return {
            "incident_type": (IncidentTransitionFormIncidentTypeRelationship,),
        }

    attribute_map = {
        "incident_type": "incident_type",
    }

    def __init__(self_, incident_type: IncidentTransitionFormIncidentTypeRelationship, **kwargs):
        """
        Relationships for creating an incident transition form.

        :param incident_type: Relationship to the incident type a transition form belongs to.
        :type incident_type: IncidentTransitionFormIncidentTypeRelationship
        """
        super().__init__(kwargs)

        self_.incident_type = incident_type
