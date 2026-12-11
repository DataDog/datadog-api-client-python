# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_error_tracking.v2.model.error_tracking_skipped_errors import ErrorTrackingSkippedErrors
    from datadog_api_client_error_tracking.v2.model.error_tracking_tracked_errors import ErrorTrackingTrackedErrors


class ErrorTrackingIngestionSummaryAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.error_tracking_skipped_errors import ErrorTrackingSkippedErrors
        from datadog_api_client_error_tracking.v2.model.error_tracking_tracked_errors import ErrorTrackingTrackedErrors

        return {
            "skipped_errors": ([ErrorTrackingSkippedErrors],),
            "tracked_errors": ([ErrorTrackingTrackedErrors],),
        }

    attribute_map = {
        "skipped_errors": "skipped_errors",
        "tracked_errors": "tracked_errors",
    }

    def __init__(
        self_,
        skipped_errors: List[ErrorTrackingSkippedErrors],
        tracked_errors: List[ErrorTrackingTrackedErrors],
        **kwargs,
    ):
        """
        Attributes of an Error Tracking ingestion summary.

        :param skipped_errors: Skipped error counts per source and skip reason.
        :type skipped_errors: [ErrorTrackingSkippedErrors]

        :param tracked_errors: Tracked error counts per source.
        :type tracked_errors: [ErrorTrackingTrackedErrors]
        """
        super().__init__(kwargs)

        self_.skipped_errors = skipped_errors
        self_.tracked_errors = tracked_errors
