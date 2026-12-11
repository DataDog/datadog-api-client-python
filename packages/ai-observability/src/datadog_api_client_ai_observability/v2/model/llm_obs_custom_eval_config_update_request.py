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
    from datadog_api_client_ai_observability.v2.model.llm_obs_custom_eval_config_update_data import (
        LLMObsCustomEvalConfigUpdateData,
    )


class LLMObsCustomEvalConfigUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_custom_eval_config_update_data import (
            LLMObsCustomEvalConfigUpdateData,
        )

        return {
            "data": (LLMObsCustomEvalConfigUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: LLMObsCustomEvalConfigUpdateData, **kwargs):
        """
        Request to create or update a custom Agent Observability evaluator configuration.

        :param data: Data object for creating or updating a custom Agent Observability evaluator configuration.
        :type data: LLMObsCustomEvalConfigUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
