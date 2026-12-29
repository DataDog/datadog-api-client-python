# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_transition_form_element import IncidentTransitionFormElement


class IncidentTransitionFormDataAttributesResponse(ModelNormal):
    validations = {
        "elements": {
            "max_items": 25,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_transition_form_element import IncidentTransitionFormElement

        return {
            "created": (datetime,),
            "elements": ([IncidentTransitionFormElement],),
            "incident_state": (str,),
            "modified": (datetime,),
        }

    attribute_map = {
        "created": "created",
        "elements": "elements",
        "incident_state": "incident_state",
        "modified": "modified",
    }

    def __init__(
        self_,
        created: datetime,
        elements: List[IncidentTransitionFormElement],
        incident_state: str,
        modified: datetime,
        **kwargs,
    ):
        """
        Attributes of an incident transition form.

        :param created: Timestamp when the transition form was created.
        :type created: datetime

        :param elements: The inputs shown on the form, in display order. A form can have at most 25 elements, and each object can appear only once.
        :type elements: [IncidentTransitionFormElement]

        :param incident_state: The incident status that shows the form when an incident moves to it.
        :type incident_state: str

        :param modified: Timestamp when the transition form was last modified.
        :type modified: datetime
        """
        super().__init__(kwargs)

        self_.created = created
        self_.elements = elements
        self_.incident_state = incident_state
        self_.modified = modified
