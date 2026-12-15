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
    from datadog_api_client_governance.v2.model.control_notification_settings_update_data import (
        ControlNotificationSettingsUpdateData,
    )


class ControlNotificationSettingsUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_governance.v2.model.control_notification_settings_update_data import (
            ControlNotificationSettingsUpdateData,
        )

        return {
            "data": (ControlNotificationSettingsUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ControlNotificationSettingsUpdateData, **kwargs):
        """
        A request to update the notification settings for a governance control.

        :param data: The data of a control notification settings update request.
        :type data: ControlNotificationSettingsUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
