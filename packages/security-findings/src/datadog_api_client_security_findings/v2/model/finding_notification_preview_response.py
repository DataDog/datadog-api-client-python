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
    from datadog_api_client_security_findings.v2.model.finding_notification_preview_response_data import (
        FindingNotificationPreviewResponseData,
    )


class FindingNotificationPreviewResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_notification_preview_response_data import (
            FindingNotificationPreviewResponseData,
        )

        return {
            "data": (FindingNotificationPreviewResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: FindingNotificationPreviewResponseData, **kwargs):
        """
        The response of the notification preview request.

        :param data: The data of the notification preview response.
        :type data: FindingNotificationPreviewResponseData
        """
        super().__init__(kwargs)

        self_.data = data
