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
    from datadog_api_client_ai_observability.v2.model.llm_obs_prompt_version_data_attributes import (
        LLMObsPromptVersionDataAttributes,
    )
    from datadog_api_client_ai_observability.v2.model.llm_obs_prompt_version_type import LLMObsPromptVersionType


class LLMObsPromptVersionData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_prompt_version_data_attributes import (
            LLMObsPromptVersionDataAttributes,
        )
        from datadog_api_client_ai_observability.v2.model.llm_obs_prompt_version_type import LLMObsPromptVersionType

        return {
            "attributes": (LLMObsPromptVersionDataAttributes,),
            "id": (str,),
            "type": (LLMObsPromptVersionType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: LLMObsPromptVersionDataAttributes, id: str, type: LLMObsPromptVersionType, **kwargs
    ):
        """
        Data object for a specific version of an Agent Observability prompt.

        :param attributes: Attributes of a specific version of an Agent Observability prompt. For a composed version, ``authoring_template`` contains its pinned include-bearing source; ordinary versions omit that attribute. Empty ``config`` is omitted when configuration authoring is disabled for the organization. Non-empty saved configuration is always returned.
        :type attributes: LLMObsPromptVersionDataAttributes

        :param id: Unique identifier of the prompt version.
        :type id: str

        :param type: Resource type of an Agent Observability prompt version.
        :type type: LLMObsPromptVersionType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
