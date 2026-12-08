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
    from datadog_api_client.v2.model.rum_retention_filter_recommendations_warning import (
        RUMRetentionFilterRecommendationsWarning,
    )


class RUMRetentionFilterRecommendationsMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rum_retention_filter_recommendations_warning import (
            RUMRetentionFilterRecommendationsWarning,
        )

        return {
            "warnings": ([RUMRetentionFilterRecommendationsWarning],),
        }

    attribute_map = {
        "warnings": "warnings",
    }

    def __init__(self_, warnings: Union[List[RUMRetentionFilterRecommendationsWarning], UnsetType] = unset, **kwargs):
        """
        Metadata about the recommendations in the response.

        :param warnings: Warnings about results that could not be fully evaluated.
        :type warnings: [RUMRetentionFilterRecommendationsWarning], optional
        """
        if warnings is not unset:
            kwargs["warnings"] = warnings
        super().__init__(kwargs)
