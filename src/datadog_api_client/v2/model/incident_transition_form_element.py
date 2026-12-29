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
    from datadog_api_client.v2.model.incident_transition_form_element_type import IncidentTransitionFormElementType


class IncidentTransitionFormElement(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_transition_form_element_type import IncidentTransitionFormElementType

        return {
            "element_type": (IncidentTransitionFormElementType,),
            "object_id": (str,),
            "required": (bool,),
        }

    attribute_map = {
        "element_type": "element_type",
        "object_id": "object_id",
        "required": "required",
    }

    def __init__(self_, element_type: IncidentTransitionFormElementType, object_id: str, required: bool, **kwargs):
        """
        An input that responders are prompted to fill in when the form is shown.

        :param element_type: The kind of input the form element asks for. ``user_defined_field`` asks for the value of an incident field; ``responder_role`` asks for a responder to fill a role.
        :type element_type: IncidentTransitionFormElementType

        :param object_id: The ID of the object the element refers to: the ID of a user-defined field of the same incident type for ``user_defined_field`` elements, or the ID of a user-defined or reserved role for ``responder_role`` elements. Reserved fields such as ``state`` cannot be used.
        :type object_id: str

        :param required: Whether responders must fill in the element before changing the incident status.
        :type required: bool
        """
        super().__init__(kwargs)

        self_.element_type = element_type
        self_.object_id = object_id
        self_.required = required
