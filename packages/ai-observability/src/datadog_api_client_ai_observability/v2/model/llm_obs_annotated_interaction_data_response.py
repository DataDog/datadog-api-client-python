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
    from datadog_api_client_ai_observability.v2.model.llm_obs_annotated_interaction_data_attributes_response import (
        LLMObsAnnotatedInteractionDataAttributesResponse,
    )
    from datadog_api_client_ai_observability.v2.model.llm_obs_annotated_interactions_type import (
        LLMObsAnnotatedInteractionsType,
    )


class LLMObsAnnotatedInteractionDataResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_annotated_interaction_data_attributes_response import (
            LLMObsAnnotatedInteractionDataAttributesResponse,
        )
        from datadog_api_client_ai_observability.v2.model.llm_obs_annotated_interactions_type import (
            LLMObsAnnotatedInteractionsType,
        )

        return {
            "attributes": (LLMObsAnnotatedInteractionDataAttributesResponse,),
            "id": (str,),
            "type": (LLMObsAnnotatedInteractionsType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: LLMObsAnnotatedInteractionDataAttributesResponse,
        id: str,
        type: LLMObsAnnotatedInteractionsType,
        **kwargs,
    ):
        """
        Data object for a single annotated interaction.

        :param attributes: Attributes containing an annotated interaction and its related events.
        :type attributes: LLMObsAnnotatedInteractionDataAttributesResponse

        :param id: Unique identifier of the interaction.
        :type id: str

        :param type: Resource type for annotated interactions.
        :type type: LLMObsAnnotatedInteractionsType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
