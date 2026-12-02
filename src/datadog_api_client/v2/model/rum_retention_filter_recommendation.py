# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.rum_retention_filter_recommendation_attributes import (
        RUMRetentionFilterRecommendationAttributes,
    )
    from datadog_api_client.v2.model.rum_retention_filter_recommendation_type import (
        RUMRetentionFilterRecommendationType,
    )


class RUMRetentionFilterRecommendation(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rum_retention_filter_recommendation_attributes import (
            RUMRetentionFilterRecommendationAttributes,
        )
        from datadog_api_client.v2.model.rum_retention_filter_recommendation_type import (
            RUMRetentionFilterRecommendationType,
        )

        return {
            "attributes": (RUMRetentionFilterRecommendationAttributes,),
            "id": (UUID,),
            "type": (RUMRetentionFilterRecommendationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: RUMRetentionFilterRecommendationAttributes,
        id: UUID,
        type: RUMRetentionFilterRecommendationType,
        **kwargs,
    ):
        """
        A suggested RUM retention filter.

        :param attributes: The filter configuration and coverage information for a recommendation.
        :type attributes: RUMRetentionFilterRecommendationAttributes

        :param id: The identifier of the recommendation.
        :type id: UUID

        :param type: The resource type for a RUM retention filter recommendation.
        :type type: RUMRetentionFilterRecommendationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
