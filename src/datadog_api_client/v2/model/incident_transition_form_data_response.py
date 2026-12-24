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
    from datadog_api_client.v2.model.incident_transition_form_data_attributes_response import (
        IncidentTransitionFormDataAttributesResponse,
    )
    from datadog_api_client.v2.model.incident_transition_form_relationships_response import (
        IncidentTransitionFormRelationshipsResponse,
    )
    from datadog_api_client.v2.model.incident_transition_form_type import IncidentTransitionFormType


class IncidentTransitionFormDataResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_transition_form_data_attributes_response import (
            IncidentTransitionFormDataAttributesResponse,
        )
        from datadog_api_client.v2.model.incident_transition_form_relationships_response import (
            IncidentTransitionFormRelationshipsResponse,
        )
        from datadog_api_client.v2.model.incident_transition_form_type import IncidentTransitionFormType

        return {
            "attributes": (IncidentTransitionFormDataAttributesResponse,),
            "id": (UUID,),
            "relationships": (IncidentTransitionFormRelationshipsResponse,),
            "type": (IncidentTransitionFormType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: IncidentTransitionFormDataAttributesResponse,
        id: UUID,
        type: IncidentTransitionFormType,
        relationships: Union[IncidentTransitionFormRelationshipsResponse, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for an incident transition form.

        :param attributes: Attributes of an incident transition form.
        :type attributes: IncidentTransitionFormDataAttributesResponse

        :param id: The ID of the transition form.
        :type id: UUID

        :param relationships: Relationships of an incident transition form.
        :type relationships: IncidentTransitionFormRelationshipsResponse, optional

        :param type: Incident transition form resource type.
        :type type: IncidentTransitionFormType
        """
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
