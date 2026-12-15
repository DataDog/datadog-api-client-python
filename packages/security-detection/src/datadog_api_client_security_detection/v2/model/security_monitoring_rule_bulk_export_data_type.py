# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringRuleBulkExportDataType(ModelSimple):
    """
    The type of the resource.

    :param value: If omitted defaults to "security_monitoring_rules_bulk_export". Must be one of ["security_monitoring_rules_bulk_export"].
    :type value: str
    """

    allowed_values = {
        "security_monitoring_rules_bulk_export",
    }
    SECURITY_MONITORING_RULES_BULK_EXPORT: ClassVar["SecurityMonitoringRuleBulkExportDataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringRuleBulkExportDataType.SECURITY_MONITORING_RULES_BULK_EXPORT = (
    SecurityMonitoringRuleBulkExportDataType("security_monitoring_rules_bulk_export")
)
