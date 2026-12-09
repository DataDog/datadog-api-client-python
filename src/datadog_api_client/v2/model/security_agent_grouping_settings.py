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
    from datadog_api_client.v2.model.security_agent_grouping_strategy import SecurityAgentGroupingStrategy
    from datadog_api_client.v2.model.security_agent_grouping_settings_version import (
        SecurityAgentGroupingSettingsVersion,
    )


class SecurityAgentGroupingSettings(ModelNormal):
    validations = {
        "strategies": {
            "max_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_grouping_strategy import SecurityAgentGroupingStrategy
        from datadog_api_client.v2.model.security_agent_grouping_settings_version import (
            SecurityAgentGroupingSettingsVersion,
        )

        return {
            "strategies": ([SecurityAgentGroupingStrategy],),
            "version": (SecurityAgentGroupingSettingsVersion,),
        }

    attribute_map = {
        "strategies": "strategies",
        "version": "version",
    }

    def __init__(
        self_, strategies: List[SecurityAgentGroupingStrategy], version: SecurityAgentGroupingSettingsVersion, **kwargs
    ):
        """
        Signal grouping configuration for Bits Security Analyst investigations.

        :param strategies: Ordered list of selected Cloud SIEM signal grouping strategies (at most 1).
        :type strategies: [SecurityAgentGroupingStrategy]

        :param version: Schema version for grouping settings.
        :type version: SecurityAgentGroupingSettingsVersion
        """
        super().__init__(kwargs)

        self_.strategies = strategies
        self_.version = version
