# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class BasicListStreamDataSource(ModelSimple):
    """
    Data source for basic list stream queries.

    :param value: Must be one of ["case_stream", "watchdog_alerts", "incidents_stream", "detection_rules", "data_observability_assets"].
    :type value: str
    """

    allowed_values = {
        "case_stream",
        "watchdog_alerts",
        "incidents_stream",
        "detection_rules",
        "data_observability_assets",
    }
    CASE_STREAM: ClassVar["BasicListStreamDataSource"]
    WATCHDOG_ALERTS: ClassVar["BasicListStreamDataSource"]
    INCIDENTS_STREAM: ClassVar["BasicListStreamDataSource"]
    DETECTION_RULES: ClassVar["BasicListStreamDataSource"]
    DATA_OBSERVABILITY_ASSETS: ClassVar["BasicListStreamDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


BasicListStreamDataSource.CASE_STREAM = BasicListStreamDataSource("case_stream")
BasicListStreamDataSource.WATCHDOG_ALERTS = BasicListStreamDataSource("watchdog_alerts")
BasicListStreamDataSource.INCIDENTS_STREAM = BasicListStreamDataSource("incidents_stream")
BasicListStreamDataSource.DETECTION_RULES = BasicListStreamDataSource("detection_rules")
BasicListStreamDataSource.DATA_OBSERVABILITY_ASSETS = BasicListStreamDataSource("data_observability_assets")
