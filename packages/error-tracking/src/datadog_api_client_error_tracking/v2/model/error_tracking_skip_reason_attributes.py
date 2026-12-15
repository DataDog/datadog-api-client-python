# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_explanations import (
        ErrorTrackingSkipReasonExplanations,
    )
    from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_managed_in import (
        ErrorTrackingSkipReasonManagedIn,
    )
    from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_severity import (
        ErrorTrackingSkipReasonSeverity,
    )


class ErrorTrackingSkipReasonAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_explanations import (
            ErrorTrackingSkipReasonExplanations,
        )
        from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_managed_in import (
            ErrorTrackingSkipReasonManagedIn,
        )
        from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_severity import (
            ErrorTrackingSkipReasonSeverity,
        )

        return {
            "category": (str,),
            "explanations": (ErrorTrackingSkipReasonExplanations,),
            "managed_in": (ErrorTrackingSkipReasonManagedIn,),
            "severity": (ErrorTrackingSkipReasonSeverity,),
            "title": (str,),
        }

    attribute_map = {
        "category": "category",
        "explanations": "explanations",
        "managed_in": "managed_in",
        "severity": "severity",
        "title": "title",
    }

    def __init__(
        self_,
        category: str,
        explanations: ErrorTrackingSkipReasonExplanations,
        severity: ErrorTrackingSkipReasonSeverity,
        title: str,
        managed_in: Union[ErrorTrackingSkipReasonManagedIn, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of an Error Tracking skip reason.

        :param category: Category of the skip reason.
        :type category: str

        :param explanations: Explanations for a skip reason, keyed by source.
        :type explanations: ErrorTrackingSkipReasonExplanations

        :param managed_in: Error Tracking settings page where you manage the skip reason.
        :type managed_in: ErrorTrackingSkipReasonManagedIn, optional

        :param severity: Whether the skip reason indicates a problem to fix or expected behavior.
        :type severity: ErrorTrackingSkipReasonSeverity

        :param title: Human-readable title of the skip reason.
        :type title: str
        """
        if managed_in is not unset:
            kwargs["managed_in"] = managed_in
        super().__init__(kwargs)

        self_.category = category
        self_.explanations = explanations
        self_.severity = severity
        self_.title = title
