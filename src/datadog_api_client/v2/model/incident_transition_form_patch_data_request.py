# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_transition_form_patch_data_attributes_request import (
        IncidentTransitionFormPatchDataAttributesRequest,
    )
    from datadog_api_client.v2.model.incident_transition_form_type import IncidentTransitionFormType


class IncidentTransitionFormPatchDataRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_transition_form_patch_data_attributes_request import (
            IncidentTransitionFormPatchDataAttributesRequest,
        )
        from datadog_api_client.v2.model.incident_transition_form_type import IncidentTransitionFormType

        return {
            "attributes": (IncidentTransitionFormPatchDataAttributesRequest,),
            "id": (UUID,),
            "type": (IncidentTransitionFormType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: IncidentTransitionFormPatchDataAttributesRequest,
        id: UUID,
        type: IncidentTransitionFormType,
        **kwargs,
    ):
        """
        Data for updating an incident transition form.

        :param attributes: Attributes for updating an incident transition form.
        :type attributes: IncidentTransitionFormPatchDataAttributesRequest

        :param id: The ID of the transition form. Must match the ``transition_form_id`` path parameter.
        :type id: UUID

        :param type: Incident transition form resource type.
        :type type: IncidentTransitionFormType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
