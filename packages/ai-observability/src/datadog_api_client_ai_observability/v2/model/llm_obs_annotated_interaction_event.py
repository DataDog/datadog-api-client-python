# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_ai_observability.v2.model.llm_obs_annotated_interaction_event_attributes import (
        LLMObsAnnotatedInteractionEventAttributes,
    )


class LLMObsAnnotatedInteractionEvent(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_annotated_interaction_event_attributes import (
            LLMObsAnnotatedInteractionEventAttributes,
        )

        return {
            "attributes": (LLMObsAnnotatedInteractionEventAttributes,),
            "id": (str,),
            "type": (str,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: LLMObsAnnotatedInteractionEventAttributes, id: str, type: str, **kwargs):
        """
        An event associated with an annotated interaction.

        :param attributes: Attributes of an event associated with an annotated interaction.
        :type attributes: LLMObsAnnotatedInteractionEventAttributes

        :param id: Unique identifier of the event.
        :type id: str

        :param type: Type of the event.
        :type type: str
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
