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
    from datadog_api_client.v1_20270101.model.computation_scope import ComputationScope
    from datadog_api_client.v1_20270101.model.retention_compute import RetentionCompute
    from datadog_api_client.v1_20270101.model.formula_retention_query_data_source import FormulaRetentionQueryDataSource
    from datadog_api_client.v1_20270101.model.retention_group_by_item import RetentionGroupByItem
    from datadog_api_client.v1_20270101.model.formula_retention_query_sampling import FormulaRetentionQuerySampling
    from datadog_api_client.v1_20270101.model.retention_search import RetentionSearch
    from datadog_api_client.v1_20270101.model.cohort_scope import CohortScope
    from datadog_api_client.v1_20270101.model.return_period_scope import ReturnPeriodScope
    from datadog_api_client.v1_20270101.model.cell_scope import CellScope


class FormulaRetentionQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.computation_scope import ComputationScope
        from datadog_api_client.v1_20270101.model.retention_compute import RetentionCompute
        from datadog_api_client.v1_20270101.model.formula_retention_query_data_source import (
            FormulaRetentionQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.retention_group_by_item import RetentionGroupByItem
        from datadog_api_client.v1_20270101.model.formula_retention_query_sampling import FormulaRetentionQuerySampling
        from datadog_api_client.v1_20270101.model.retention_search import RetentionSearch

        return {
            "computation_scope": (ComputationScope,),
            "compute": (RetentionCompute,),
            "data_source": (FormulaRetentionQueryDataSource,),
            "exclude_anonymous_traffic": (bool,),
            "group_by": ([RetentionGroupByItem],),
            "name": (str,),
            "sampling": (FormulaRetentionQuerySampling,),
            "search": (RetentionSearch,),
        }

    attribute_map = {
        "computation_scope": "computation_scope",
        "compute": "compute",
        "data_source": "data_source",
        "exclude_anonymous_traffic": "exclude_anonymous_traffic",
        "group_by": "group_by",
        "name": "name",
        "sampling": "sampling",
        "search": "search",
    }

    def __init__(
        self_,
        compute: RetentionCompute,
        data_source: FormulaRetentionQueryDataSource,
        name: str,
        search: RetentionSearch,
        computation_scope: Union[ComputationScope, CohortScope, ReturnPeriodScope, CellScope, UnsetType] = unset,
        exclude_anonymous_traffic: Union[bool, UnsetType] = unset,
        group_by: Union[List[RetentionGroupByItem], UnsetType] = unset,
        sampling: Union[FormulaRetentionQuerySampling, UnsetType] = unset,
        **kwargs,
    ):
        """
        Formula Retention Query.

        :param computation_scope: Defines the scope at which we compute the retention query
            This can be at the cohort (row) level, return period (column) level, or cell level.
        :type computation_scope: ComputationScope, optional

        :param compute: Retention Compute.
        :type compute: RetentionCompute

        :param data_source: Data source for the query.
        :type data_source: FormulaRetentionQueryDataSource

        :param exclude_anonymous_traffic: Whether to exclude anonymous traffic.
        :type exclude_anonymous_traffic: bool, optional

        :param group_by: Retention Group By.
        :type group_by: [RetentionGroupByItem], optional

        :param name: the variable name that will be used in a formula
        :type name: str

        :param sampling: Formula Retention Query Sampling.
        :type sampling: FormulaRetentionQuerySampling, optional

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
        self_.name = name
        self_.search = search
