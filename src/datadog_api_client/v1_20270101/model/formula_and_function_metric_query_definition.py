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
    from datadog_api_client.v1_20270101.model.formula_and_function_metric_aggregation import (
        FormulaAndFunctionMetricAggregation,
    )
    from datadog_api_client.v1_20270101.model.formula_and_function_metric_data_source import (
        FormulaAndFunctionMetricDataSource,
    )
    from datadog_api_client.v1_20270101.model.formula_and_function_metric_semantic_mode import (
        FormulaAndFunctionMetricSemanticMode,
    )


class FormulaAndFunctionMetricQueryDefinition(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.formula_and_function_metric_aggregation import (
            FormulaAndFunctionMetricAggregation,
        )
        from datadog_api_client.v1_20270101.model.formula_and_function_metric_data_source import (
            FormulaAndFunctionMetricDataSource,
        )
        from datadog_api_client.v1_20270101.model.formula_and_function_metric_semantic_mode import (
            FormulaAndFunctionMetricSemanticMode,
        )

        return {
            "aggregator": (FormulaAndFunctionMetricAggregation,),
            "byoc_cluster": (str,),
            "cross_org_uuids": ([str],),
            "data_source": (FormulaAndFunctionMetricDataSource,),
            "name": (str,),
            "query": (str,),
            "semantic_mode": (FormulaAndFunctionMetricSemanticMode,),
        }

    attribute_map = {
        "aggregator": "aggregator",
        "byoc_cluster": "byoc_cluster",
        "cross_org_uuids": "cross_org_uuids",
        "data_source": "data_source",
        "name": "name",
        "query": "query",
        "semantic_mode": "semantic_mode",
    }

    def __init__(
        self_,
        data_source: FormulaAndFunctionMetricDataSource,
        name: str,
        query: str,
        aggregator: Union[FormulaAndFunctionMetricAggregation, UnsetType] = unset,
        byoc_cluster: Union[str, UnsetType] = unset,
        cross_org_uuids: Union[List[str], UnsetType] = unset,
        semantic_mode: Union[FormulaAndFunctionMetricSemanticMode, UnsetType] = unset,
        **kwargs,
    ):
        """
        Formula And Function Metric Query Definition.

        :param aggregator: Formula And Function Metric Aggregation.
        :type aggregator: FormulaAndFunctionMetricAggregation, optional

        :param byoc_cluster: Identifier of the BYOC (Bring Your Own Cloud) data plane to route this query to.
            The value is a customer-defined data plane ID (e.g. ``'dp-eu-central-1'`` ), sourced from
            ``GET /api/v2/byoc/dataplanes``. When undefined, the query is served by Datadog's default storage.
        :type byoc_cluster: str, optional

        :param cross_org_uuids: UUIDs of orgs to query, used when querying a different org than the one doing the querying (cross-org queries)
        :type cross_org_uuids: [str], optional

        :param data_source: Formula And Function Metric Data Source.
        :type data_source: FormulaAndFunctionMetricDataSource

        :param name: Name of the query for use in formulas.
        :type name: str

        :param query: Query.
        :type query: str

        :param semantic_mode: Semantic mode for metrics queries.

            * ``native`` : Only include data matching the metric name specified in the query.
            * ``combined`` : Include data for the named metric as well as equivalent metrics from other naming schemes (such as OpenTelemetry).
        :type semantic_mode: FormulaAndFunctionMetricSemanticMode, optional
        """
        if aggregator is not unset:
            kwargs["aggregator"] = aggregator
        if byoc_cluster is not unset:
            kwargs["byoc_cluster"] = byoc_cluster
        if cross_org_uuids is not unset:
            kwargs["cross_org_uuids"] = cross_org_uuids
        if semantic_mode is not unset:
            kwargs["semantic_mode"] = semantic_mode
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.name = name
        self_.query = query
