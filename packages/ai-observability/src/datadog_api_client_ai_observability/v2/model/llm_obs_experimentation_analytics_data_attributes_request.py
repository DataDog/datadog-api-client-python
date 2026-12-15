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
    from datadog_api_client_ai_observability.v2.model.llm_obs_experimentation_analytics_aggregate import (
        LLMObsExperimentationAnalyticsAggregate,
    )


class LLMObsExperimentationAnalyticsDataAttributesRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_experimentation_analytics_aggregate import (
            LLMObsExperimentationAnalyticsAggregate,
        )

        return {
            "aggregate": (LLMObsExperimentationAnalyticsAggregate,),
        }

    attribute_map = {
        "aggregate": "aggregate",
    }

    def __init__(self_, aggregate: LLMObsExperimentationAnalyticsAggregate, **kwargs):
        """
        Attributes for an analytics request.

        :param aggregate: Analytics aggregation parameters.
        :type aggregate: LLMObsExperimentationAnalyticsAggregate
        """
        super().__init__(kwargs)

        self_.aggregate = aggregate
