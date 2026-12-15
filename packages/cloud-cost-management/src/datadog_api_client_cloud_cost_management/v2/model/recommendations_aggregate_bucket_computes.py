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
    pass


class RecommendationsAggregateBucketComputes(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_bucket_value import (
            RecommendationsAggregateBucketValue,
        )

        return (RecommendationsAggregateBucketValue,)

    def __init__(self_, **kwargs):
        """
        The bucket's value for each compute, keyed by ``output``. A compute with no value in the bucket is left
        out.
        """
        super().__init__(kwargs)
