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
    from datadog_api_client_ai_observability.v2.model.llm_obs_project_update_data_request import (
        LLMObsProjectUpdateDataRequest,
    )


class LLMObsProjectUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_project_update_data_request import (
            LLMObsProjectUpdateDataRequest,
        )

        return {
            "data": (LLMObsProjectUpdateDataRequest,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: LLMObsProjectUpdateDataRequest, **kwargs):
        """
        Request to partially update an Agent Observability project.

        :param data: Data object for updating an Agent Observability project.
        :type data: LLMObsProjectUpdateDataRequest
        """
        super().__init__(kwargs)

        self_.data = data
