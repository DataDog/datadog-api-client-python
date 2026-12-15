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
    from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_source import ErrorTrackingIngestionSource
    from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_top import ErrorTrackingIngestionTop


class ErrorTrackingTrackedErrors(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_source import (
            ErrorTrackingIngestionSource,
        )
        from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_top import ErrorTrackingIngestionTop

        return {
            "count": (int,),
            "query": (str,),
            "source": (ErrorTrackingIngestionSource,),
            "top": (ErrorTrackingIngestionTop,),
        }

    attribute_map = {
        "count": "count",
        "query": "query",
        "source": "source",
        "top": "top",
    }

    def __init__(
        self_, count: int, query: str, source: ErrorTrackingIngestionSource, top: ErrorTrackingIngestionTop, **kwargs
    ):
        """
        Tracked error counts for one source.

        :param count: Number of tracked errors for this source.
        :type count: int

        :param query: Event search query that finds these tracked errors on the source.
        :type query: str

        :param source: Error Tracking ingestion source.
        :type source: ErrorTrackingIngestionSource

        :param top: Top breakdown of where errors come from.
        :type top: ErrorTrackingIngestionTop
        """
        super().__init__(kwargs)

        self_.count = count
        self_.query = query
        self_.source = source
        self_.top = top
