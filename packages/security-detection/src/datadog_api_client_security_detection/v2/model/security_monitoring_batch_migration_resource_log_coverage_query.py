# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resource_log_coverage_error import (
        SecurityMonitoringBatchMigrationResourceLogCoverageError,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resource_log_coverage_scope import (
        SecurityMonitoringBatchMigrationResourceLogCoverageScope,
    )


class SecurityMonitoringBatchMigrationResourceLogCoverageQuery(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resource_log_coverage_error import (
            SecurityMonitoringBatchMigrationResourceLogCoverageError,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resource_log_coverage_scope import (
            SecurityMonitoringBatchMigrationResourceLogCoverageScope,
        )

        return {
            "error": (SecurityMonitoringBatchMigrationResourceLogCoverageError,),
            "_from": (datetime,),
            "query": (str,),
            "rule_query_index": (int,),
            "rule_query_name": (str,),
            "scope": (SecurityMonitoringBatchMigrationResourceLogCoverageScope,),
            "siem_count": (int,),
            "to": (datetime,),
            "total_count": (int,),
        }

    attribute_map = {
        "error": "error",
        "_from": "from",
        "query": "query",
        "rule_query_index": "rule_query_index",
        "rule_query_name": "rule_query_name",
        "scope": "scope",
        "siem_count": "siem_count",
        "to": "to",
        "total_count": "total_count",
    }

    def __init__(
        self_,
        query: str,
        rule_query_index: int,
        rule_query_name: str,
        scope: SecurityMonitoringBatchMigrationResourceLogCoverageScope,
        error: Union[SecurityMonitoringBatchMigrationResourceLogCoverageError, UnsetType] = unset,
        _from: Union[datetime, UnsetType] = unset,
        siem_count: Union[int, UnsetType] = unset,
        to: Union[datetime, UnsetType] = unset,
        total_count: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        The log counts for one query. A successful count has ``from`` , ``to`` , ``total_count`` , and
        ``siem_count``. A failed count has ``error`` instead.

        :param error: Why the count is missing. ``query_failed`` means the count query failed.
        :type error: SecurityMonitoringBatchMigrationResourceLogCoverageError, optional

        :param _from: The start of the counted time window, in RFC 3339 format.
        :type _from: datetime, optional

        :param query: The log search query that was counted.
        :type query: str

        :param rule_query_index: The index of the query in the rule's ``queries``.
        :type rule_query_index: int

        :param rule_query_name: The name of the query in the rule, or an empty string if it has none.
        :type rule_query_name: str

        :param scope: What was counted: ``rule_query`` for the rule's own query, or ``log_source`` for one source
            it names, counted because the rule query matched nothing.
        :type scope: SecurityMonitoringBatchMigrationResourceLogCoverageScope

        :param siem_count: The number of those logs that Cloud SIEM analyzed.
        :type siem_count: int, optional

        :param to: The end of the counted time window, in RFC 3339 format.
        :type to: datetime, optional

        :param total_count: The number of logs the query matched in the window, across all indexes and Flex storage.
        :type total_count: int, optional
        """
        if error is not unset:
            kwargs["error"] = error
        if _from is not unset:
            kwargs["_from"] = _from
        if siem_count is not unset:
            kwargs["siem_count"] = siem_count
        if to is not unset:
            kwargs["to"] = to
        if total_count is not unset:
            kwargs["total_count"] = total_count
        super().__init__(kwargs)

        self_.query = query
        self_.rule_query_index = rule_query_index
        self_.rule_query_name = rule_query_name
        self_.scope = scope
