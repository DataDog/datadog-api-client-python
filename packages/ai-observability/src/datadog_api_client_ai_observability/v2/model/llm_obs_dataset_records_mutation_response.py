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
    from datadog_api_client_ai_observability.v2.model.llm_obs_dataset_records_mutation_data import (
        LLMObsDatasetRecordsMutationData,
    )


class LLMObsDatasetRecordsMutationResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_dataset_records_mutation_data import (
            LLMObsDatasetRecordsMutationData,
        )

        return {
            "data": ([LLMObsDatasetRecordsMutationData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[LLMObsDatasetRecordsMutationData], **kwargs):
        """
        Response containing records after a create or update operation.

        :param data: List of affected dataset records.
        :type data: [LLMObsDatasetRecordsMutationData]
        """
        super().__init__(kwargs)

        self_.data = data
