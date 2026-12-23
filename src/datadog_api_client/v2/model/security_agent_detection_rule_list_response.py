# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_detection_rule_data import SecurityAgentDetectionRuleData
    from datadog_api_client.v2.model.security_agent_detection_rule_list_meta import SecurityAgentDetectionRuleListMeta


class SecurityAgentDetectionRuleListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_detection_rule_data import SecurityAgentDetectionRuleData
        from datadog_api_client.v2.model.security_agent_detection_rule_list_meta import (
            SecurityAgentDetectionRuleListMeta,
        )

        return {
            "data": ([SecurityAgentDetectionRuleData],),
            "meta": (SecurityAgentDetectionRuleListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: List[SecurityAgentDetectionRuleData], meta: SecurityAgentDetectionRuleListMeta, **kwargs):
        """
        Response containing one page of detection rules.

        :param data: The rules on this page, sorted by ID.
        :type data: [SecurityAgentDetectionRuleData]

        :param meta: Metadata of a detection rule list.
        :type meta: SecurityAgentDetectionRuleListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
