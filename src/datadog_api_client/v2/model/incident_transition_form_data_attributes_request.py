# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_transition_form_element import IncidentTransitionFormElement


class IncidentTransitionFormDataAttributesRequest(ModelNormal):
    validations = {
        "elements": {
            "max_items": 25,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_transition_form_element import IncidentTransitionFormElement

        return {
            "elements": ([IncidentTransitionFormElement],),
            "incident_state": (str,),
        }

    attribute_map = {
        "elements": "elements",
        "incident_state": "incident_state",
    }

    def __init__(self_, elements: List[IncidentTransitionFormElement], incident_state: str, **kwargs):
        """
        Attributes for creating an incident transition form.

        :param elements: The inputs shown on the form, in display order. A form can have at most 25 elements, and each object can appear only once.
        :type elements: [IncidentTransitionFormElement]

        :param incident_state: The incident status that shows the form when an incident moves to it. Must be one of the statuses of the incident type, and each status can have only one form.
        :type incident_state: str
        """
        super().__init__(kwargs)

        self_.elements = elements
        self_.incident_state = incident_state
