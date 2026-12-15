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
    from datadog_api_client_security_findings.v2.model.finding_notification_preview_response_attributes import (
        FindingNotificationPreviewResponseAttributes,
    )
    from datadog_api_client_security_findings.v2.model.finding_notification_preview_response_type import (
        FindingNotificationPreviewResponseType,
    )


class FindingNotificationPreviewResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_notification_preview_response_attributes import (
            FindingNotificationPreviewResponseAttributes,
        )
        from datadog_api_client_security_findings.v2.model.finding_notification_preview_response_type import (
            FindingNotificationPreviewResponseType,
        )

        return {
            "attributes": (FindingNotificationPreviewResponseAttributes,),
            "id": (str,),
            "type": (FindingNotificationPreviewResponseType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: FindingNotificationPreviewResponseAttributes,
        id: str,
        type: FindingNotificationPreviewResponseType,
        **kwargs,
    ):
        """
        The data of the notification preview response.

        :param attributes: The attributes of the notification preview response.
        :type attributes: FindingNotificationPreviewResponseAttributes

        :param id: An identifier for this response. The preview saves no rule, so this ID doesn't match any stored notification rule.
        :type id: str

        :param type: The type of the notification preview response.
        :type type: FindingNotificationPreviewResponseType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
