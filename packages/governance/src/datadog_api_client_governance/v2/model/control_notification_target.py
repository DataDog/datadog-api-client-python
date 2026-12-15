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
    from datadog_api_client_governance.v2.model.control_notification_target_type import ControlNotificationTargetType


class ControlNotificationTarget(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_governance.v2.model.control_notification_target_type import (
            ControlNotificationTargetType,
        )

        return {
            "handle": (str,),
            "type": (ControlNotificationTargetType,),
        }

    attribute_map = {
        "handle": "handle",
        "type": "type",
    }

    def __init__(self_, handle: str, type: ControlNotificationTargetType, **kwargs):
        """
        A destination that receives notifications for an event type.

        :param handle: The destination handle, such as an email address, Slack channel, or user handle.
        :type handle: str

        :param type: The type of notification destination.
        :type type: ControlNotificationTargetType
        """
        super().__init__(kwargs)

        self_.handle = handle
        self_.type = type
