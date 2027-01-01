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
    from datadog_api_client.v1_20270101.model.formula_graph_query_compute import FormulaGraphQueryCompute
    from datadog_api_client.v1_20270101.model.formula_graph_query_data_source import FormulaGraphQueryDataSource
    from datadog_api_client.v1_20270101.model.formula_graph_query_group_by_item import FormulaGraphQueryGroupByItem
    from datadog_api_client.v1_20270101.model.graph_query_search import GraphQuerySearch
    from datadog_api_client.v1_20270101.model.formula_semantic_mode import FormulaSemanticMode
    from datadog_api_client.v1_20270101.model.storage_type import StorageType


class FormulaGraphQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.formula_graph_query_compute import FormulaGraphQueryCompute
        from datadog_api_client.v1_20270101.model.formula_graph_query_data_source import FormulaGraphQueryDataSource
        from datadog_api_client.v1_20270101.model.formula_graph_query_group_by_item import FormulaGraphQueryGroupByItem
        from datadog_api_client.v1_20270101.model.graph_query_search import GraphQuerySearch
        from datadog_api_client.v1_20270101.model.formula_semantic_mode import FormulaSemanticMode
        from datadog_api_client.v1_20270101.model.storage_type import StorageType

        return {
            "compute": (FormulaGraphQueryCompute,),
            "data_source": (FormulaGraphQueryDataSource,),
            "group_by": ([FormulaGraphQueryGroupByItem],),
            "name": (str,),
            "search": (GraphQuerySearch,),
            "semantic_mode": (FormulaSemanticMode,),
            "storage": (StorageType,),
        }

    attribute_map = {
        "compute": "compute",
        "data_source": "data_source",
        "group_by": "group_by",
        "name": "name",
        "search": "search",
        "semantic_mode": "semantic_mode",
        "storage": "storage",
    }

    def __init__(
        self_,
        compute: FormulaGraphQueryCompute,
        data_source: FormulaGraphQueryDataSource,
        name: str,
        search: GraphQuerySearch,
        group_by: Union[List[FormulaGraphQueryGroupByItem], UnsetType] = unset,
        semantic_mode: Union[FormulaSemanticMode, UnsetType] = unset,
        storage: Union[StorageType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Formula Graph Query.

        :param compute: Aggregation computation configuration.
        :type compute: FormulaGraphQueryCompute

        :param data_source: Data source for the query.
        :type data_source: FormulaGraphQueryDataSource

        :param group_by: Grouping rules for aggregating results.
        :type group_by: [FormulaGraphQueryGroupByItem], optional

        :param name: the variable name that will be used in a formula
        :type name: str

        :param search: Graph query search definition mapping step names to event query filter strings.
        :type search: GraphQuerySearch

        :param semantic_mode: Semantic mode for metrics queries.

            * ``native`` : Only include data matching the metric name specified in the query.
            * ``combined`` : Include data for the named metric as well as equivalent metrics from other naming schemes (such as OpenTelemetry).
        :type semantic_mode: FormulaSemanticMode, optional

        :param storage: Storage Type.
        :type storage: StorageType, optional
        """
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if semantic_mode is not unset:
            kwargs["semantic_mode"] = semantic_mode
        if storage is not unset:
            kwargs["storage"] = storage
        super().__init__(kwargs)

        self_.compute = compute
        self_.data_source = data_source
        self_.name = name
        self_.search = search
