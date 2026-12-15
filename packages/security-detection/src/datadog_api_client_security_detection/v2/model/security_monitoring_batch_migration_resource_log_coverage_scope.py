# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringBatchMigrationResourceLogCoverageScope(ModelSimple):
    """
    What was counted: `rule_query` for the rule's own query, or `log_source` for one source
        it names, counted because the rule query matched nothing.

    :param value: Must be one of ["rule_query", "log_source"].
    :type value: str
    """

    allowed_values = {
        "rule_query",
        "log_source",
    }
    RULE_QUERY: ClassVar["SecurityMonitoringBatchMigrationResourceLogCoverageScope"]
    LOG_SOURCE: ClassVar["SecurityMonitoringBatchMigrationResourceLogCoverageScope"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringBatchMigrationResourceLogCoverageScope.RULE_QUERY = (
    SecurityMonitoringBatchMigrationResourceLogCoverageScope("rule_query")
)
SecurityMonitoringBatchMigrationResourceLogCoverageScope.LOG_SOURCE = (
    SecurityMonitoringBatchMigrationResourceLogCoverageScope("log_source")
)
