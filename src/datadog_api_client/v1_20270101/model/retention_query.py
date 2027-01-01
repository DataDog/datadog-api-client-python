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
    from datadog_api_client.v1_20270101.model.retention_query_computation_scope import RetentionQueryComputationScope
    from datadog_api_client.v1_20270101.model.retention_compute import RetentionCompute
    from datadog_api_client.v1_20270101.model.retention_query_data_source import RetentionQueryDataSource
    from datadog_api_client.v1_20270101.model.retention_group_by_item import RetentionGroupByItem
    from datadog_api_client.v1_20270101.model.retention_query_sampling import RetentionQuerySampling
    from datadog_api_client.v1_20270101.model.retention_search import RetentionSearch
    from datadog_api_client.v1_20270101.model.cohort_scope import CohortScope
    from datadog_api_client.v1_20270101.model.return_period_scope import ReturnPeriodScope


class RetentionQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.retention_query_computation_scope import (
            RetentionQueryComputationScope,
        )
        from datadog_api_client.v1_20270101.model.retention_compute import RetentionCompute
        from datadog_api_client.v1_20270101.model.retention_query_data_source import RetentionQueryDataSource
        from datadog_api_client.v1_20270101.model.retention_group_by_item import RetentionGroupByItem
        from datadog_api_client.v1_20270101.model.retention_query_sampling import RetentionQuerySampling
        from datadog_api_client.v1_20270101.model.retention_search import RetentionSearch

        return {
            "computation_scope": (RetentionQueryComputationScope,),
            "compute": (RetentionCompute,),
            "data_source": (RetentionQueryDataSource,),
            "exclude_anonymous_traffic": (bool,),
            "group_by": ([RetentionGroupByItem],),
            "sampling": (RetentionQuerySampling,),
            "search": (RetentionSearch,),
        }

    attribute_map = {
        "computation_scope": "computation_scope",
        "compute": "compute",
        "data_source": "data_source",
        "exclude_anonymous_traffic": "exclude_anonymous_traffic",
        "group_by": "group_by",
        "sampling": "sampling",
        "search": "search",
    }

    def __init__(
        self_,
        compute: RetentionCompute,
        data_source: RetentionQueryDataSource,
        search: RetentionSearch,
        computation_scope: Union[RetentionQueryComputationScope, CohortScope, ReturnPeriodScope, UnsetType] = unset,
        exclude_anonymous_traffic: Union[bool, UnsetType] = unset,
        group_by: Union[List[RetentionGroupByItem], UnsetType] = unset,
        sampling: Union[RetentionQuerySampling, UnsetType] = unset,
        **kwargs,
    ):
        """
        Retention Query.

        :param computation_scope: Retention Query Computation Scope.
        :type computation_scope: RetentionQueryComputationScope, optional

        :param compute: Retention Compute.
        :type compute: RetentionCompute

        :param data_source: Data source for the query.
        :type data_source: RetentionQueryDataSource

        :param exclude_anonymous_traffic: Whether to exclude anonymous traffic.
        :type exclude_anonymous_traffic: bool, optional

        :param group_by: Retention Group By.
        :type group_by: [RetentionGroupByItem], optional

        :param sampling: Retention Query Sampling.
        :type sampling: RetentionQuerySampling, optional

        :param search: Retention Search.
        :type search: RetentionSearch
        """
        if computation_scope is not unset:
            kwargs["computation_scope"] = computation_scope
        if exclude_anonymous_traffic is not unset:
            kwargs["exclude_anonymous_traffic"] = exclude_anonymous_traffic
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if sampling is not unset:
            kwargs["sampling"] = sampling
        super().__init__(kwargs)

        self_.compute = compute
        self_.data_source = data_source
        self_.search = search
