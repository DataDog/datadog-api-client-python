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
    from datadog_api_client_security_detection.v2.model.security_monitoring_signals_bulk_triage_event_attributes import (
        SecurityMonitoringSignalsBulkTriageEventAttributes,
    )


class SecurityMonitoringSignalsBulkTriageEvent(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_signals_bulk_triage_event_attributes import (
            SecurityMonitoringSignalsBulkTriageEventAttributes,
        )

        return {
            "event": (SecurityMonitoringSignalsBulkTriageEventAttributes,),
            "id": (str,),
        }

    attribute_map = {
        "event": "event",
        "id": "id",
    }

    def __init__(self_, event: SecurityMonitoringSignalsBulkTriageEventAttributes, id: str, **kwargs):
        """
        A single signal event entry in a bulk triage update response.

        :param event: Triage attributes of a security signal returned in a bulk update response.
        :type event: SecurityMonitoringSignalsBulkTriageEventAttributes

        :param id: The unique ID of the security signal.
        :type id: str
        """
        super().__init__(kwargs)

        self_.event = event
        self_.id = id
