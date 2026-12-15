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
    from datadog_api_client_ai_observability.v2.model.llm_obs_patterns_config_response_data import (
        LLMObsPatternsConfigResponseData,
    )


class LLMObsPatternsConfigResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_patterns_config_response_data import (
            LLMObsPatternsConfigResponseData,
        )

        return {
            "data": (LLMObsPatternsConfigResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: LLMObsPatternsConfigResponseData, **kwargs):
        """
        Response containing a single Agent Observability patterns configuration.

        :param data: Data object of an Agent Observability patterns configuration.
        :type data: LLMObsPatternsConfigResponseData
        """
        super().__init__(kwargs)

        self_.data = data
