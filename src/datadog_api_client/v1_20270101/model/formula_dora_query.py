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
    from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition_compute import (
        FormulaAndFunctionEventQueryDefinitionCompute,
    )
    from datadog_api_client.v1_20270101.model.formula_dora_query_data_source import FormulaDoraQueryDataSource
    from datadog_api_client.v1_20270101.model.formula_and_function_event_query_group_by import (
        FormulaAndFunctionEventQueryGroupBy,
    )
    from datadog_api_client.v1_20270101.model.dora_indexes import DoraIndexes
    from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition_search import (
        FormulaAndFunctionEventQueryDefinitionSearch,
    )


class FormulaDoraQuery(ModelNormal):
    validations = {
        "indexes": {
            "max_items": 1,
            "min_items": 1,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition_compute import (
            FormulaAndFunctionEventQueryDefinitionCompute,
        )
        from datadog_api_client.v1_20270101.model.formula_dora_query_data_source import FormulaDoraQueryDataSource
        from datadog_api_client.v1_20270101.model.formula_and_function_event_query_group_by import (
            FormulaAndFunctionEventQueryGroupBy,
        )
        from datadog_api_client.v1_20270101.model.dora_indexes import DoraIndexes
        from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition_search import (
            FormulaAndFunctionEventQueryDefinitionSearch,
        )

        return {
            "compute": (FormulaAndFunctionEventQueryDefinitionCompute,),
            "data_source": (FormulaDoraQueryDataSource,),
            "group_by": ([FormulaAndFunctionEventQueryGroupBy],),
            "indexes": ([DoraIndexes],),
            "name": (str,),
            "search": (FormulaAndFunctionEventQueryDefinitionSearch,),
        }

    attribute_map = {
        "compute": "compute",
        "data_source": "data_source",
        "group_by": "group_by",
        "indexes": "indexes",
        "name": "name",
        "search": "search",
    }

    def __init__(
        self_,
        compute: FormulaAndFunctionEventQueryDefinitionCompute,
        data_source: FormulaDoraQueryDataSource,
        indexes: List[DoraIndexes],
        name: str,
        group_by: Union[List[FormulaAndFunctionEventQueryGroupBy], UnsetType] = unset,
        search: Union[FormulaAndFunctionEventQueryDefinitionSearch, UnsetType] = unset,
        **kwargs,
    ):
        """
        Formula Dora Query.

        :param compute: Formula And Function Event Query Definition Compute.
        :type compute: FormulaAndFunctionEventQueryDefinitionCompute

        :param data_source: Data source for the query.
        :type data_source: FormulaDoraQueryDataSource

        :param group_by: Grouping rules for aggregating results.
        :type group_by: [FormulaAndFunctionEventQueryGroupBy], optional

        :param indexes: List of indexes to query.
        :type indexes: [DoraIndexes]

        :param name: the variable name that will be used in a formula
        :type name: str

        :param search: Search query configuration for events-platform queries.
        :type search: FormulaAndFunctionEventQueryDefinitionSearch, optional
        """
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if search is not unset:
            kwargs["search"] = search
        super().__init__(kwargs)

        self_.compute = compute
        self_.data_source = data_source
        self_.indexes = indexes
        self_.name = name
