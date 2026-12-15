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
    from datadog_api_client_security_findings.v2.model.update_finding_notification_rule_data import (
        UpdateFindingNotificationRuleData,
    )


class UpdateFindingNotificationRuleRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.update_finding_notification_rule_data import (
            UpdateFindingNotificationRuleData,
        )

        return {
            "data": (UpdateFindingNotificationRuleData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: UpdateFindingNotificationRuleData, **kwargs):
        """
        The body of the notification rule update request.

        :param data: The data of the notification rule update request. The ``id`` must match the ``notification_rule_id`` path parameter.
        :type data: UpdateFindingNotificationRuleData
        """
        super().__init__(kwargs)

        self_.data = data
