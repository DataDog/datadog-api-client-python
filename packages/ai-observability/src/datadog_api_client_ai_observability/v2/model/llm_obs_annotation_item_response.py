# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_ai_observability.v2.model.llm_obs_annotation_label_value_response import (
        LLMObsAnnotationLabelValueResponse,
    )


class LLMObsAnnotationItemResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_annotation_label_value_response import (
            LLMObsAnnotationLabelValueResponse,
        )

        return {
            "annotator": (str,),
            "created_at": (datetime,),
            "created_by": (str,),
            "id": (str,),
            "interaction_id": (str,),
            "label_values": ([LLMObsAnnotationLabelValueResponse],),
            "modified_at": (datetime,),
            "modified_by": (str,),
        }

    attribute_map = {
        "annotator": "annotator",
        "created_at": "created_at",
        "created_by": "created_by",
        "id": "id",
        "interaction_id": "interaction_id",
        "label_values": "label_values",
        "modified_at": "modified_at",
        "modified_by": "modified_by",
    }

    def __init__(
        self_,
        created_at: datetime,
        created_by: str,
        id: str,
        interaction_id: str,
        label_values: List[LLMObsAnnotationLabelValueResponse],
        modified_at: datetime,
        modified_by: str,
        annotator: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A single annotation on an interaction, as returned by the API.

        :param annotator: Caller-supplied name or identifier for the external person or automated system that produced the labels.
            The value is stored and returned as provided. It is not a Datadog user ID or login, and it is not
            resolved against Datadog users.
        :type annotator: str, optional

        :param created_at: Timestamp when the annotation was created.
        :type created_at: datetime

        :param created_by: Identifier of the user who created the annotation.
        :type created_by: str

        :param id: Unique identifier of the annotation.
        :type id: str

        :param interaction_id: Identifier of the interaction this annotation belongs to.
        :type interaction_id: str

        :param label_values: Label values for this annotation. Each entry references a label schema by ID
            and provides the corresponding value.
        :type label_values: [LLMObsAnnotationLabelValueResponse]

        :param modified_at: Timestamp when the annotation was last modified.
        :type modified_at: datetime

        :param modified_by: Identifier of the user who last modified the annotation.
        :type modified_by: str
        """
        if annotator is not unset:
            kwargs["annotator"] = annotator
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.created_by = created_by
        self_.id = id
        self_.interaction_id = interaction_id
        self_.label_values = label_values
        self_.modified_at = modified_at
        self_.modified_by = modified_by
