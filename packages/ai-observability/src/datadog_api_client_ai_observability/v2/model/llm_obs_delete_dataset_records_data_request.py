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
    from datadog_api_client_ai_observability.v2.model.llm_obs_delete_dataset_records_data_attributes_request import (
        LLMObsDeleteDatasetRecordsDataAttributesRequest,
    )
    from datadog_api_client_ai_observability.v2.model.llm_obs_dataset_type import LLMObsDatasetType


class LLMObsDeleteDatasetRecordsDataRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_delete_dataset_records_data_attributes_request import (
            LLMObsDeleteDatasetRecordsDataAttributesRequest,
        )
        from datadog_api_client_ai_observability.v2.model.llm_obs_dataset_type import LLMObsDatasetType

        return {
            "attributes": (LLMObsDeleteDatasetRecordsDataAttributesRequest,),
            "type": (LLMObsDatasetType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: LLMObsDeleteDatasetRecordsDataAttributesRequest, type: LLMObsDatasetType, **kwargs):
        """
        Data object for deleting records from an Agent Observability dataset.

        :param attributes: Attributes for deleting records from an Agent Observability dataset.
        :type attributes: LLMObsDeleteDatasetRecordsDataAttributesRequest

        :param type: Resource type of an Agent Observability dataset.
        :type type: LLMObsDatasetType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
