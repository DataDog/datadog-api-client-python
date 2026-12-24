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
    from datadog_api_client.v2.model.incident_transition_form_data_attributes_request import (
        IncidentTransitionFormDataAttributesRequest,
    )
    from datadog_api_client.v2.model.incident_transition_form_relationships_request import (
        IncidentTransitionFormRelationshipsRequest,
    )
    from datadog_api_client.v2.model.incident_transition_form_type import IncidentTransitionFormType


class IncidentTransitionFormDataRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_transition_form_data_attributes_request import (
            IncidentTransitionFormDataAttributesRequest,
        )
        from datadog_api_client.v2.model.incident_transition_form_relationships_request import (
            IncidentTransitionFormRelationshipsRequest,
        )
        from datadog_api_client.v2.model.incident_transition_form_type import IncidentTransitionFormType

        return {
            "attributes": (IncidentTransitionFormDataAttributesRequest,),
            "relationships": (IncidentTransitionFormRelationshipsRequest,),
            "type": (IncidentTransitionFormType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: IncidentTransitionFormDataAttributesRequest,
        relationships: IncidentTransitionFormRelationshipsRequest,
        type: IncidentTransitionFormType,
        **kwargs,
    ):
        """
        Data for creating an incident transition form.

        :param attributes: Attributes for creating an incident transition form.
        :type attributes: IncidentTransitionFormDataAttributesRequest

        :param relationships: Relationships for creating an incident transition form.
        :type relationships: IncidentTransitionFormRelationshipsRequest

        :param type: Incident transition form resource type.
        :type type: IncidentTransitionFormType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.relationships = relationships
        self_.type = type
