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
    from datadog_api_client_ai_observability.v2.model.llm_obs_experimentation_analytics_data_attributes_request import (
        LLMObsExperimentationAnalyticsDataAttributesRequest,
    )
    from datadog_api_client_ai_observability.v2.model.llm_obs_experimentation_type import LLMObsExperimentationType


class LLMObsExperimentationAnalyticsDataRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_experimentation_analytics_data_attributes_request import (
            LLMObsExperimentationAnalyticsDataAttributesRequest,
        )
        from datadog_api_client_ai_observability.v2.model.llm_obs_experimentation_type import LLMObsExperimentationType

        return {
            "attributes": (LLMObsExperimentationAnalyticsDataAttributesRequest,),
            "type": (LLMObsExperimentationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: LLMObsExperimentationAnalyticsDataAttributesRequest,
        type: LLMObsExperimentationType,
        **kwargs,
    ):
        """
        Data object for an analytics request.

        :param attributes: Attributes for an analytics request.
        :type attributes: LLMObsExperimentationAnalyticsDataAttributesRequest

        :param type: Resource type for experimentation search and analytics operations.
        :type type: LLMObsExperimentationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
