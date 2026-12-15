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
    from datadog_api_client_ai_observability.v2.model.llm_obs_patterns_trigger_response_attributes import (
        LLMObsPatternsTriggerResponseAttributes,
    )
    from datadog_api_client_ai_observability.v2.model.llm_obs_patterns_trigger_response_type import (
        LLMObsPatternsTriggerResponseType,
    )


class LLMObsPatternsTriggerResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_patterns_trigger_response_attributes import (
            LLMObsPatternsTriggerResponseAttributes,
        )
        from datadog_api_client_ai_observability.v2.model.llm_obs_patterns_trigger_response_type import (
            LLMObsPatternsTriggerResponseType,
        )

        return {
            "attributes": (LLMObsPatternsTriggerResponseAttributes,),
            "id": (str,),
            "type": (LLMObsPatternsTriggerResponseType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: LLMObsPatternsTriggerResponseAttributes,
        id: str,
        type: LLMObsPatternsTriggerResponseType,
        **kwargs,
    ):
        """
        Data object of an Agent Observability patterns trigger response.

        :param attributes: Attributes of an Agent Observability patterns trigger response.
        :type attributes: LLMObsPatternsTriggerResponseAttributes

        :param id: The ID of the patterns configuration that was run.
        :type id: str

        :param type: Resource type of an Agent Observability patterns trigger response.
        :type type: LLMObsPatternsTriggerResponseType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
