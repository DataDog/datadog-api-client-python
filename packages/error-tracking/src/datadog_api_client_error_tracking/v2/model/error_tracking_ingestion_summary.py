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
    from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_summary_attributes import (
        ErrorTrackingIngestionSummaryAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_summary_type import (
        ErrorTrackingIngestionSummaryType,
    )


class ErrorTrackingIngestionSummary(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_summary_attributes import (
            ErrorTrackingIngestionSummaryAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.error_tracking_ingestion_summary_type import (
            ErrorTrackingIngestionSummaryType,
        )

        return {
            "attributes": (ErrorTrackingIngestionSummaryAttributes,),
            "id": (str,),
            "type": (ErrorTrackingIngestionSummaryType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ErrorTrackingIngestionSummaryAttributes,
        id: str,
        type: ErrorTrackingIngestionSummaryType,
        **kwargs,
    ):
        """
        Error Tracking ingestion summary resource.

        :param attributes: Attributes of an Error Tracking ingestion summary.
        :type attributes: ErrorTrackingIngestionSummaryAttributes

        :param id: Deterministic identifier for the queried scope.
        :type id: str

        :param type: Type of the ingestion summary resource.
        :type type: ErrorTrackingIngestionSummaryType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
