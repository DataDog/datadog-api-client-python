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
    from datadog_api_client_ai_observability.v2.model.llm_obs_update_prompt_version_data import (
        LLMObsUpdatePromptVersionData,
    )


class LLMObsUpdatePromptVersionRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_update_prompt_version_data import (
            LLMObsUpdatePromptVersionData,
        )

        return {
            "data": (LLMObsUpdatePromptVersionData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: LLMObsUpdatePromptVersionData, **kwargs):
        """
        Request to update an Agent Observability prompt version's metadata or feature-flag environments.

        :param data: Data object for updating an Agent Observability prompt version.
        :type data: LLMObsUpdatePromptVersionData
        """
        super().__init__(kwargs)

        self_.data = data
