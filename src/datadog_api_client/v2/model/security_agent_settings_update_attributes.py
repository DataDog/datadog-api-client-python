# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_minimum_severity import SecurityAgentMinimumSeverity


class SecurityAgentSettingsUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_minimum_severity import SecurityAgentMinimumSeverity

        return {
            "minimum_severity": (SecurityAgentMinimumSeverity,),
        }

    attribute_map = {
        "minimum_severity": "minimum_severity",
    }

    def __init__(self_, minimum_severity: Union[SecurityAgentMinimumSeverity, UnsetType] = unset, **kwargs):
        """
        The settings to change. At least one is required.

        :param minimum_severity: The lowest signal severity that Bits Security Analyst investigates automatically. It is ``medium`` until the
            organization changes it, and goes back to ``medium`` when Bits Security Analyst is turned off. It does not turn
            on any detection rule: a lower severity adds investigations only for rules that Bits Security Analyst is
            already turned on for. The query filter and the supported sources still apply. It does not apply to
            investigations started by a person or through the API.
        :type minimum_severity: SecurityAgentMinimumSeverity, optional
        """
        if minimum_severity is not unset:
            kwargs["minimum_severity"] = minimum_severity
        super().__init__(kwargs)
