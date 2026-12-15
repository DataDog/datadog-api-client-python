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
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_request_attributes import (
        RecommendationsAggregateRequestAttributes,
    )
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_request_data_type import (
        RecommendationsAggregateRequestDataType,
    )


class RecommendationsAggregateRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_request_attributes import (
            RecommendationsAggregateRequestAttributes,
        )
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_request_data_type import (
            RecommendationsAggregateRequestDataType,
        )

        return {
            "attributes": (RecommendationsAggregateRequestAttributes,),
            "type": (RecommendationsAggregateRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: RecommendationsAggregateRequestAttributes,
        type: RecommendationsAggregateRequestDataType,
        **kwargs,
    ):
        """
        JSON:API resource for a cost recommendations aggregate request.

        :param attributes: The recommendations to aggregate, and what to compute over them.
        :type attributes: RecommendationsAggregateRequestAttributes

        :param type: Cost recommendations aggregate request resource type.
        :type type: RecommendationsAggregateRequestDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
