# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ErrorTrackingIngestionSource(ModelSimple):
    """
    Error Tracking ingestion source.

    :param value: Must be one of ["apm", "logs", "rum", "llmobs"].
    :type value: str
    """

    allowed_values = {
        "apm",
        "logs",
        "rum",
        "llmobs",
    }
    APM: ClassVar["ErrorTrackingIngestionSource"]
    LOGS: ClassVar["ErrorTrackingIngestionSource"]
    RUM: ClassVar["ErrorTrackingIngestionSource"]
    LLMOBS: ClassVar["ErrorTrackingIngestionSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ErrorTrackingIngestionSource.APM = ErrorTrackingIngestionSource("apm")
ErrorTrackingIngestionSource.LOGS = ErrorTrackingIngestionSource("logs")
ErrorTrackingIngestionSource.RUM = ErrorTrackingIngestionSource("rum")
ErrorTrackingIngestionSource.LLMOBS = ErrorTrackingIngestionSource("llmobs")
