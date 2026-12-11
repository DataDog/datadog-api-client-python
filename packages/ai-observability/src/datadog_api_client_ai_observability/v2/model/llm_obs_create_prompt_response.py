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
    from datadog_api_client_ai_observability.v2.model.llm_obs_create_prompt_response_data import (
        LLMObsCreatePromptResponseData,
    )


class LLMObsCreatePromptResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_create_prompt_response_data import (
            LLMObsCreatePromptResponseData,
        )

        return {
            "data": (LLMObsCreatePromptResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: LLMObsCreatePromptResponseData, **kwargs):
        """
        Response returned after creating an Agent Observability prompt.

        :param data: Data object returned after creating an Agent Observability prompt.
        :type data: LLMObsCreatePromptResponseData
        """
        super().__init__(kwargs)

        self_.data = data
