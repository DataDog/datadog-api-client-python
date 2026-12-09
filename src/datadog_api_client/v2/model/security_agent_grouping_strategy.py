# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_grouping_on_match import SecurityAgentGroupingOnMatch


class SecurityAgentGroupingStrategy(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_grouping_on_match import SecurityAgentGroupingOnMatch

        return {
            "on_match": (SecurityAgentGroupingOnMatch,),
            "strategy_id": (str,),
        }

    attribute_map = {
        "on_match": "on_match",
        "strategy_id": "strategy_id",
    }

    def __init__(self_, on_match: SecurityAgentGroupingOnMatch, strategy_id: str, **kwargs):
        """
        A Cloud SIEM signal grouping strategy selected for Bits Security Analyst.

        :param on_match: Behavior applied when a signal matches a grouping strategy.
        :type on_match: SecurityAgentGroupingOnMatch

        :param strategy_id: Identifier of the Cloud SIEM signal grouping strategy.
        :type strategy_id: str
        """
        super().__init__(kwargs)

        self_.on_match = on_match
        self_.strategy_id = strategy_id
