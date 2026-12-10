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
    from datadog_api_client.v2.model.security_agent_rule_activation_data import SecurityAgentRuleActivationData
    from datadog_api_client.v2.model.security_agent_rule_activation_list_meta import SecurityAgentRuleActivationListMeta


class SecurityAgentRuleActivationListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_rule_activation_data import SecurityAgentRuleActivationData
        from datadog_api_client.v2.model.security_agent_rule_activation_list_meta import (
            SecurityAgentRuleActivationListMeta,
        )

        return {
            "data": ([SecurityAgentRuleActivationData],),
            "meta": (SecurityAgentRuleActivationListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_, data: List[SecurityAgentRuleActivationData], meta: SecurityAgentRuleActivationListMeta, **kwargs
    ):
        """
        Response containing a paginated list of detection rule activations.

        :param data: List of detection rule activation objects.
        :type data: [SecurityAgentRuleActivationData]

        :param meta: Metadata for rule activation list responses.
        :type meta: SecurityAgentRuleActivationListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
