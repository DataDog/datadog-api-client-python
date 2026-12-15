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
    from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_attributes import (
        ErrorTrackingSkipReasonAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_type import ErrorTrackingSkipReasonType


class ErrorTrackingSkipReason(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_attributes import (
            ErrorTrackingSkipReasonAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_type import (
            ErrorTrackingSkipReasonType,
        )

        return {
            "attributes": (ErrorTrackingSkipReasonAttributes,),
            "id": (str,),
            "type": (ErrorTrackingSkipReasonType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: ErrorTrackingSkipReasonAttributes, id: str, type: ErrorTrackingSkipReasonType, **kwargs
    ):
        """
        Error Tracking skip reason resource.

        :param attributes: Attributes of an Error Tracking skip reason.
        :type attributes: ErrorTrackingSkipReasonAttributes

        :param id: Identifier of the skip reason stored on skipped events.
        :type id: str

        :param type: Type of the skip reason resource.
        :type type: ErrorTrackingSkipReasonType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
