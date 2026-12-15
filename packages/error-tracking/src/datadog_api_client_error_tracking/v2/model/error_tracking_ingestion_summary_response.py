# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_summary import (
        ErrorTrackingIngestionSummary,
    )


class ErrorTrackingIngestionSummaryResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_summary import (
            ErrorTrackingIngestionSummary,
        )

        return {
            "data": (ErrorTrackingIngestionSummary,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ErrorTrackingIngestionSummary, **kwargs):
        """
        Response containing the Error Tracking ingestion summary.

        :param data: Error Tracking ingestion summary resource.
        :type data: ErrorTrackingIngestionSummary
        """
        super().__init__(kwargs)

        self_.data = data
