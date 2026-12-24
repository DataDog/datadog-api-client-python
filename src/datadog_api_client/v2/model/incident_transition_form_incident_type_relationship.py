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
    from datadog_api_client.v2.model.incident_transition_form_incident_type_relationship_data import (
        IncidentTransitionFormIncidentTypeRelationshipData,
    )


class IncidentTransitionFormIncidentTypeRelationship(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_transition_form_incident_type_relationship_data import (
            IncidentTransitionFormIncidentTypeRelationshipData,
        )

        return {
            "data": (IncidentTransitionFormIncidentTypeRelationshipData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: IncidentTransitionFormIncidentTypeRelationshipData, **kwargs):
        """
        Relationship to the incident type a transition form belongs to.

        :param data: Data for the incident type relationship of a transition form.
        :type data: IncidentTransitionFormIncidentTypeRelationshipData
        """
        super().__init__(kwargs)

        self_.data = data
