# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ErrorTrackingIngestionSummaryType(ModelSimple):
    """
    Type of the ingestion summary resource.

    :param value: If omitted defaults to "error_tracking_ingestion_summary". Must be one of ["error_tracking_ingestion_summary"].
    :type value: str
    """

    allowed_values = {
        "error_tracking_ingestion_summary",
    }
    ERROR_TRACKING_INGESTION_SUMMARY: ClassVar["ErrorTrackingIngestionSummaryType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ErrorTrackingIngestionSummaryType.ERROR_TRACKING_INGESTION_SUMMARY = ErrorTrackingIngestionSummaryType(
    "error_tracking_ingestion_summary"
)
