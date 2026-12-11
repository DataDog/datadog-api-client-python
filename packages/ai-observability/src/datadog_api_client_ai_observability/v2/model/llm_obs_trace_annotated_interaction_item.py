# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
)


if TYPE_CHECKING:
    from datadog_api_client_ai_observability.v2.model.llm_obs_annotation_item import LLMObsAnnotationItem
    from datadog_api_client_ai_observability.v2.model.llm_obs_trace_interaction_type import LLMObsTraceInteractionType


class LLMObsTraceAnnotatedInteractionItem(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_annotation_item import LLMObsAnnotationItem
        from datadog_api_client_ai_observability.v2.model.llm_obs_trace_interaction_type import (
            LLMObsTraceInteractionType,
        )

        return {
            "annotations": ([LLMObsAnnotationItem],),
            "can_annotate": (bool,),
            "content_id": (str,),
            "created_at": (datetime,),
            "id": (str,),
            "modified_at": (datetime,),
            "type": (LLMObsTraceInteractionType,),
        }

    attribute_map = {
        "annotations": "annotations",
        "can_annotate": "can_annotate",
        "content_id": "content_id",
        "created_at": "created_at",
        "id": "id",
        "modified_at": "modified_at",
        "type": "type",
    }

    def __init__(
        self_,
        annotations: List[LLMObsAnnotationItem],
        can_annotate: bool,
        content_id: str,
        created_at: datetime,
        id: str,
        modified_at: datetime,
        type: LLMObsTraceInteractionType,
        **kwargs,
    ):
        """
        A trace, experiment trace, or session interaction with its associated annotations.

        :param annotations: List of annotations for this interaction.
        :type annotations: [LLMObsAnnotationItem]

        :param can_annotate: Whether the current caller can annotate this interaction.
        :type can_annotate: bool

        :param content_id: Upstream entity identifier supplied by the caller.
        :type content_id: str

        :param created_at: Timestamp when the interaction was added to the queue.
        :type created_at: datetime

        :param id: Unique identifier of the interaction.
        :type id: str

        :param modified_at: Timestamp when the interaction was last updated.
        :type modified_at: datetime

        :param type: Type of an upstream-entity interaction.
        :type type: LLMObsTraceInteractionType
        """
        super().__init__(kwargs)

        self_.annotations = annotations
        self_.can_annotate = can_annotate
        self_.content_id = content_id
        self_.created_at = created_at
        self_.id = id
        self_.modified_at = modified_at
        self_.type = type
