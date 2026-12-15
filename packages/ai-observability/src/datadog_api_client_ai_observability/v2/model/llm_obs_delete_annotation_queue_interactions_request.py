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
    from datadog_api_client_ai_observability.v2.model.llm_obs_delete_annotation_queue_interactions_data_request import (
        LLMObsDeleteAnnotationQueueInteractionsDataRequest,
    )


class LLMObsDeleteAnnotationQueueInteractionsRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_delete_annotation_queue_interactions_data_request import (
            LLMObsDeleteAnnotationQueueInteractionsDataRequest,
        )

        return {
            "data": (LLMObsDeleteAnnotationQueueInteractionsDataRequest,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: LLMObsDeleteAnnotationQueueInteractionsDataRequest, **kwargs):
        """
        Request to delete interactions from an Agent Observability annotation queue.

        :param data: Data object for deleting interactions from an annotation queue.
        :type data: LLMObsDeleteAnnotationQueueInteractionsDataRequest
        """
        super().__init__(kwargs)

        self_.data = data
