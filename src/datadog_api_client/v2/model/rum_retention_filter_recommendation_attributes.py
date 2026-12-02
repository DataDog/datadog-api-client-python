# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.rum_retention_filter_recommendation_category import (
        RUMRetentionFilterRecommendationCategory,
    )
    from datadog_api_client.v2.model.rum_retention_filter_recommendation_event_type import (
        RUMRetentionFilterRecommendationEventType,
    )
    from datadog_api_client.v2.model.rum_retention_filter_recommendation_source import (
        RUMRetentionFilterRecommendationSource,
    )


class RUMRetentionFilterRecommendationAttributes(ModelNormal):
    validations = {
        "sample_rate": {
            "inclusive_maximum": 100,
            "inclusive_minimum": 0.1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rum_retention_filter_recommendation_category import (
            RUMRetentionFilterRecommendationCategory,
        )
        from datadog_api_client.v2.model.rum_retention_filter_recommendation_event_type import (
            RUMRetentionFilterRecommendationEventType,
        )
        from datadog_api_client.v2.model.rum_retention_filter_recommendation_source import (
            RUMRetentionFilterRecommendationSource,
        )

        return {
            "category": (RUMRetentionFilterRecommendationCategory,),
            "event_type": (RUMRetentionFilterRecommendationEventType,),
            "matching_retention_filter_ids": ([str],),
            "name": (str,),
            "query": (str,),
            "sample_rate": (float,),
            "source": (RUMRetentionFilterRecommendationSource,),
        }

    attribute_map = {
        "category": "category",
        "event_type": "event_type",
        "matching_retention_filter_ids": "matching_retention_filter_ids",
        "name": "name",
        "query": "query",
        "sample_rate": "sample_rate",
        "source": "source",
    }

    def __init__(
        self_,
        category: RUMRetentionFilterRecommendationCategory,
        event_type: RUMRetentionFilterRecommendationEventType,
        name: str,
        query: str,
        sample_rate: float,
        source: RUMRetentionFilterRecommendationSource,
        matching_retention_filter_ids: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        The filter configuration and coverage information for a recommendation.

        :param category: The category in which the recommendation is displayed.
        :type category: RUMRetentionFilterRecommendationCategory

        :param event_type: The RUM event type that the suggested filter applies to.
        :type event_type: RUMRetentionFilterRecommendationEventType

        :param matching_retention_filter_ids: IDs of existing retention filters that cover this recommendation. Omitted when no filter
            matches or coverage could not be evaluated. Check ``meta.warnings`` before concluding that
            a recommendation is uncovered.
        :type matching_retention_filter_ids: [str], optional

        :param name: The suggested filter name.
        :type name: str

        :param query: The suggested filter query.
        :type query: str

        :param sample_rate: The percentage of matching events the recommended filter should retain.
        :type sample_rate: float

        :param source: Whether the recommendation is static or based on the application's RUM data.
        :type source: RUMRetentionFilterRecommendationSource
        """
        if matching_retention_filter_ids is not unset:
            kwargs["matching_retention_filter_ids"] = matching_retention_filter_ids
        super().__init__(kwargs)

        self_.category = category
        self_.event_type = event_type
        self_.name = name
        self_.query = query
        self_.sample_rate = sample_rate
        self_.source = source
