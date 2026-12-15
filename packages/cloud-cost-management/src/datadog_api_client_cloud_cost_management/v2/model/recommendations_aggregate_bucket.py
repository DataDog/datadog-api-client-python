# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_bucket_by import (
        RecommendationsAggregateBucketBy,
    )
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_bucket_computes import (
        RecommendationsAggregateBucketComputes,
    )


class RecommendationsAggregateBucket(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_bucket_by import (
            RecommendationsAggregateBucketBy,
        )
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_bucket_computes import (
            RecommendationsAggregateBucketComputes,
        )

        return {
            "by": (RecommendationsAggregateBucketBy,),
            "computes": (RecommendationsAggregateBucketComputes,),
            "currency": (str,),
        }

    attribute_map = {
        "by": "by",
        "computes": "computes",
        "currency": "currency",
    }

    def __init__(
        self_,
        by: RecommendationsAggregateBucketBy,
        computes: RecommendationsAggregateBucketComputes,
        currency: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The computes of one group of recommendations.

        :param by: The bucket's value for each ``group_by`` field, keyed by the ``expression`` as written in the request.
        :type by: RecommendationsAggregateBucketBy

        :param computes: The bucket's value for each compute, keyed by ``output``. A compute with no value in the bucket is left
            out.
        :type computes: RecommendationsAggregateBucketComputes

        :param currency: ISO 4217 currency code of the bucket's monetary computes. Present only when the request has a
            monetary compute. Empty for recommendations recorded without a currency. A ``__TOTAL__`` bucket
            has the currency only when the other buckets have exactly one non-empty currency; with more,
            it has none, and its monetary computes are left out.
        :type currency: str, optional
        """
        if currency is not unset:
            kwargs["currency"] = currency
        super().__init__(kwargs)

        self_.by = by
        self_.computes = computes
