# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_transition_form_element import IncidentTransitionFormElement


class IncidentTransitionFormPatchDataAttributesRequest(ModelNormal):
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
        }

    attribute_map = {
        "elements": "elements",
    }

    def __init__(self_, elements: Union[List[IncidentTransitionFormElement], UnsetType] = unset, **kwargs):
        """
        Attributes for updating an incident transition form.

        :param elements: The inputs shown on the form, in display order. A form can have at most 25 elements, and each object can appear only once.
        :type elements: [IncidentTransitionFormElement], optional
        """
        if elements is not unset:
            kwargs["elements"] = elements
        super().__init__(kwargs)
