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
    from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_data_source import (
        MonitorFormulaAndFunctionApmMetricDataSource,
    )
    from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_operation_mode import (
        MonitorFormulaAndFunctionApmMetricOperationMode,
    )
    from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_span_kind import (
        MonitorFormulaAndFunctionApmMetricSpanKind,
    )
    from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_stat import (
        MonitorFormulaAndFunctionApmMetricStat,
    )


class MonitorFormulaAndFunctionApmMetricQueryDefinition(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_data_source import (
            MonitorFormulaAndFunctionApmMetricDataSource,
        )
        from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_operation_mode import (
            MonitorFormulaAndFunctionApmMetricOperationMode,
        )
        from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_span_kind import (
            MonitorFormulaAndFunctionApmMetricSpanKind,
        )
        from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_stat import (
            MonitorFormulaAndFunctionApmMetricStat,
        )

        return {
            "data_source": (MonitorFormulaAndFunctionApmMetricDataSource,),
            "group_by": ([str],),
            "name": (str,),
            "operation_mode": (MonitorFormulaAndFunctionApmMetricOperationMode,),
            "operation_name": (str,),
            "query_filter": (str,),
            "resource_hash": (str,),
            "resource_name": (str,),
            "service": (str,),
            "span_kind": (MonitorFormulaAndFunctionApmMetricSpanKind,),
            "stat": (MonitorFormulaAndFunctionApmMetricStat,),
        }

    attribute_map = {
        "data_source": "data_source",
        "group_by": "group_by",
        "name": "name",
        "operation_mode": "operation_mode",
        "operation_name": "operation_name",
        "query_filter": "query_filter",
        "resource_hash": "resource_hash",
        "resource_name": "resource_name",
        "service": "service",
        "span_kind": "span_kind",
        "stat": "stat",
    }

    def __init__(
        self_,
        data_source: MonitorFormulaAndFunctionApmMetricDataSource,
        name: str,
        stat: MonitorFormulaAndFunctionApmMetricStat,
        group_by: Union[List[str], UnsetType] = unset,
        operation_mode: Union[MonitorFormulaAndFunctionApmMetricOperationMode, UnsetType] = unset,
        operation_name: Union[str, UnsetType] = unset,
        query_filter: Union[str, UnsetType] = unset,
        resource_hash: Union[str, UnsetType] = unset,
        resource_name: Union[str, UnsetType] = unset,
        service: Union[str, UnsetType] = unset,
        span_kind: Union[MonitorFormulaAndFunctionApmMetricSpanKind, UnsetType] = unset,
        **kwargs,
    ):
        """
        A formula and functions APM metric query.

        :param data_source: Data source for APM metric queries.
        :type data_source: MonitorFormulaAndFunctionApmMetricDataSource

        :param group_by: List of tags to group by.
        :type group_by: [str], optional

        :param name: Name of the query for use in formulas.
        :type name: str

        :param operation_mode: Operation mode used for aggregate operation values.
        :type operation_mode: MonitorFormulaAndFunctionApmMetricOperationMode, optional

        :param operation_name: Name of the operation on the service. Must not be set when ``operation_mode`` is set.
        :type operation_name: str, optional

        :param query_filter: Query filter to apply to the APM metric query.
        :type query_filter: str, optional

        :param resource_hash: Hash of the resource name. Use this field to identify the resource instead of ``resource_name``.
        :type resource_hash: str, optional

        :param resource_name: Name of the APM resource to query.
        :type resource_name: str, optional

        :param service: Name of the APM service to query.
        :type service: str, optional

        :param span_kind: Span kind to query. Required when ``operation_mode`` is ``union``. Must not be set when ``operation_mode`` is ``primary``.
        :type span_kind: MonitorFormulaAndFunctionApmMetricSpanKind, optional

        :param stat: Statistic to compute for an APM metric query.
        :type stat: MonitorFormulaAndFunctionApmMetricStat
        """
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if operation_mode is not unset:
            kwargs["operation_mode"] = operation_mode
        if operation_name is not unset:
            kwargs["operation_name"] = operation_name
        if query_filter is not unset:
            kwargs["query_filter"] = query_filter
        if resource_hash is not unset:
            kwargs["resource_hash"] = resource_hash
        if resource_name is not unset:
            kwargs["resource_name"] = resource_name
        if service is not unset:
            kwargs["service"] = service
        if span_kind is not unset:
            kwargs["span_kind"] = span_kind
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.name = name
        self_.stat = stat
