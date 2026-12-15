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
    from datadog_api_client_ai_observability.v2.model.llm_obs_patterns_config_upsert_request_data import (
        LLMObsPatternsConfigUpsertRequestData,
    )


class LLMObsPatternsConfigUpsertRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_patterns_config_upsert_request_data import (
            LLMObsPatternsConfigUpsertRequestData,
        )

        return {
            "data": (LLMObsPatternsConfigUpsertRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: LLMObsPatternsConfigUpsertRequestData, **kwargs):
        """
        Request to create or update an Agent Observability patterns configuration.

        :param data: Data object for creating or updating an Agent Observability patterns configuration.
        :type data: LLMObsPatternsConfigUpsertRequestData
        """
        super().__init__(kwargs)

        self_.data = data
