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
    from datadog_api_client_security_findings.v2.model.create_finding_notification_rule_data import (
        CreateFindingNotificationRuleData,
    )


class CreateFindingNotificationRuleRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.create_finding_notification_rule_data import (
            CreateFindingNotificationRuleData,
        )

        return {
            "data": (CreateFindingNotificationRuleData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CreateFindingNotificationRuleData, **kwargs):
        """
        The body of the notification rule create request.

        :param data: The data of the notification rule create request.
        :type data: CreateFindingNotificationRuleData
        """
        super().__init__(kwargs)

        self_.data = data
