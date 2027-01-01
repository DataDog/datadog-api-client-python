# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class MonitorFormulaAndFunctionQueryDefinition(ModelComposed):
    def __init__(self, **kwargs):
        """
        A formula and function query.

        :param compute: Compute options.
        :type compute: MonitorFormulaAndFunctionEventQueryDefinitionCompute

        :param data_source: Data source for event platform-based queries.
        :type data_source: MonitorFormulaAndFunctionEventsDataSource

        :param group_by: Group by options.
        :type group_by: [MonitorFormulaAndFunctionEventQueryGroupBy], optional

        :param indexes: An array of index names to query in the stream. Omit or use `[]` to query all indexes at once.
        :type indexes: [str], optional

        :param name: Name of the query for use in formulas.
        :type name: str

        :param search: Search options.
        :type search: MonitorFormulaAndFunctionEventQueryDefinitionSearch, optional

        :param aggregator: Aggregation methods for metric queries.
        :type aggregator: MonitorFormulaAndFunctionCostAggregator, optional

        :param query: The monitor query.
        :type query: str

        :param filter: Filter expression used to match on data entities. Uses Aastra query syntax.
        :type filter: str

        :param measure: The data quality measure to query. Common values include:
            `bytes`, `cardinality`, `custom`, `freshness`, `max`, `mean`, `min`,
            `nullness`, `percent_negative`, `percent_zero`, `row_count`, `stddev`,
            `sum`, `uniqueness`. `data-jobs alert` job duration monitors use `duration`.
            Additional values may be supported.
        :type measure: str

        :param monitor_options: Monitor configuration options for data quality queries.
        :type monitor_options: MonitorFormulaAndFunctionDataQualityMonitorOptions, optional

        :param run_filter: Optional filter on individual runs, using metrics filter syntax.
            Only supported by `data-jobs alert` job duration monitors.
        :type run_filter: str, optional

        :param schema_version: Schema version for the data quality query.
        :type schema_version: str, optional

        :param scope: Optional scoping expression to further filter metrics. Uses metrics filter syntax.
            This is useful when an entity has been configured to emit metrics with additional tags.
        :type scope: str, optional

        :param job_type: The type of job being monitored. Valid values include:
            `databricks.job`, `spark.application`, `airflow.dag`, `dbt.job`, `glue.job`, `adf.pipeline`.
            The `aastra` dialect also accepts `airflow.job`, `dbt.model`, and `dbt.test`.
            Custom job types are supported with the `custom.ol.` prefix.
        :type job_type: str

        :param jobs_query: Filter expression used to select the jobs to monitor. Its syntax depends on `query_dialect`:
            a metric tag filter such as `job_name:smoke*` for `metric`, or an Aastra entity search
            such as ``search for databricks_job where `@team:data-eng` `` for `aastra`.
        :type jobs_query: str

        :param query_dialect: Query dialect for data jobs queries. Valid values are `metric` and `aastra`.
        :type query_dialect: str

        :param augment_query: Augment query for aggregate augmented queries. Can be an events query or a reference table query.
        :type augment_query: MonitorFormulaAndFunctionAggregateAugmentQuery

        :param base_query: Base query for aggregate queries. Can be an events query or a metrics query.
        :type base_query: MonitorFormulaAndFunctionAggregateBaseQuery

        :param join_condition: Join condition for aggregate augmented queries.
        :type join_condition: MonitorFormulaAndFunctionAggregateQueryJoinCondition

        :param filter_query: Filter query for aggregate filtered queries. Can be an events query or a reference table query.
        :type filter_query: MonitorFormulaAndFunctionAggregateFilterQuery

        :param filters: Filter conditions for the query.
        :type filters: [MonitorFormulaAndFunctionAggregateQueryFilter]

        :param operation_mode: Operation mode used for aggregate operation values.
        :type operation_mode: MonitorFormulaAndFunctionApmMetricOperationMode, optional

        :param operation_name: Name of the operation on the service. Must not be set when `operation_mode` is set.
        :type operation_name: str, optional

        :param query_filter: Query filter to apply to the APM metric query.
        :type query_filter: str, optional

        :param resource_hash: Hash of the resource name. Use this field to identify the resource instead of `resource_name`.
        :type resource_hash: str, optional

        :param resource_name: Name of the APM resource to query.
        :type resource_name: str, optional

        :param service: Name of the APM service to query.
        :type service: str, optional

        :param span_kind: Span kind to query. Required when `operation_mode` is `union`. Must not be set when `operation_mode` is `primary`.
        :type span_kind: MonitorFormulaAndFunctionApmMetricSpanKind, optional

        :param stat: Statistic to compute for an APM metric query.
        :type stat: MonitorFormulaAndFunctionApmMetricStat
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v1.model.monitor_formula_and_function_event_query_definition import (
            MonitorFormulaAndFunctionEventQueryDefinition,
        )
        from datadog_api_client.v1.model.monitor_formula_and_function_cost_query_definition import (
            MonitorFormulaAndFunctionCostQueryDefinition,
        )
        from datadog_api_client.v1.model.monitor_formula_and_function_data_quality_query_definition import (
            MonitorFormulaAndFunctionDataQualityQueryDefinition,
        )
        from datadog_api_client.v1.model.monitor_formula_and_function_data_jobs_query_definition import (
            MonitorFormulaAndFunctionDataJobsQueryDefinition,
        )
        from datadog_api_client.v1.model.monitor_formula_and_function_aggregate_augmented_query_definition import (
            MonitorFormulaAndFunctionAggregateAugmentedQueryDefinition,
        )
        from datadog_api_client.v1.model.monitor_formula_and_function_aggregate_filtered_query_definition import (
            MonitorFormulaAndFunctionAggregateFilteredQueryDefinition,
        )
        from datadog_api_client.v1.model.monitor_formula_and_function_metric_query_definition import (
            MonitorFormulaAndFunctionMetricQueryDefinition,
        )
        from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_query_definition import (
            MonitorFormulaAndFunctionApmMetricQueryDefinition,
        )

        return {
            "oneOf": [
                MonitorFormulaAndFunctionEventQueryDefinition,
                MonitorFormulaAndFunctionCostQueryDefinition,
                MonitorFormulaAndFunctionDataQualityQueryDefinition,
                MonitorFormulaAndFunctionDataJobsQueryDefinition,
                MonitorFormulaAndFunctionAggregateAugmentedQueryDefinition,
                MonitorFormulaAndFunctionAggregateFilteredQueryDefinition,
                MonitorFormulaAndFunctionMetricQueryDefinition,
                MonitorFormulaAndFunctionApmMetricQueryDefinition,
            ],
        }
