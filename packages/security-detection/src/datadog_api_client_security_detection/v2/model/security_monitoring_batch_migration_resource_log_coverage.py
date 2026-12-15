# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resource_log_coverage_query import (
        SecurityMonitoringBatchMigrationResourceLogCoverageQuery,
    )


class SecurityMonitoringBatchMigrationResourceLogCoverage(ModelNormal):
    _nullable = True

    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_batch_migration_resource_log_coverage_query import (
            SecurityMonitoringBatchMigrationResourceLogCoverageQuery,
        )

        return {
            "created_at": (datetime,),
            "queries": ([SecurityMonitoringBatchMigrationResourceLogCoverageQuery],),
        }

    attribute_map = {
        "created_at": "created_at",
        "queries": "queries",
    }

    def __init__(
        self_, created_at: datetime, queries: List[SecurityMonitoringBatchMigrationResourceLogCoverageQuery], **kwargs
    ):
        """
        How many of the logs the translated rule matches are analyzed by Cloud SIEM.

        :param created_at: When the counts were computed, in RFC 3339 format.
        :type created_at: datetime

        :param queries: One entry per counted query, in the order of the rule's queries.
        :type queries: [SecurityMonitoringBatchMigrationResourceLogCoverageQuery]
        """
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.queries = queries
