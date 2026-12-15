# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_ai_observability.v2.model.llm_obs_annotation_queue_data_response import (
        LLMObsAnnotationQueueDataResponse,
    )


class LLMObsAnnotationQueuesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_annotation_queue_data_response import (
            LLMObsAnnotationQueueDataResponse,
        )

        return {
            "data": ([LLMObsAnnotationQueueDataResponse],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[LLMObsAnnotationQueueDataResponse], **kwargs):
        """
        Response containing a list of Agent Observability annotation queues.

        :param data: List of annotation queues.
        :type data: [LLMObsAnnotationQueueDataResponse]
        """
        super().__init__(kwargs)

        self_.data = data
