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
    validations = {
        "query_filter": {
            "max_length": 512,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_minimum_severity import SecurityAgentMinimumSeverity

        return {
            "minimum_severity": (SecurityAgentMinimumSeverity,),
            "query_filter": (str,),
        }

    attribute_map = {
        "minimum_severity": "minimum_severity",
        "query_filter": "query_filter",
    }

    def __init__(
        self_,
        minimum_severity: Union[SecurityAgentMinimumSeverity, UnsetType] = unset,
        query_filter: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The settings to change. At least one is required.

        :param minimum_severity: The lowest signal severity that Bits Security Analyst investigates automatically. It is ``medium`` until the
            organization changes it, and goes back to ``medium`` when Bits Security Analyst is turned off. It does not turn
            on any detection rule: a lower severity adds investigations only for rules that Bits Security Analyst is
            already turned on for. The query filter and the supported sources still apply. It does not apply to
            investigations started by a person or through the API.
        :type minimum_severity: SecurityAgentMinimumSeverity, optional

        :param query_filter: The query that a signal must match for Bits Security Analyst to investigate it automatically. It uses the
            signal search syntax, without the full-text search on all attributes ( ``*:`` ). Values are case-sensitive, and
            operators such as ``AND`` and ``OR`` must be uppercase. An empty string means no filter: send one to remove the
            filter. A query that is not valid, or ``null`` , gets a ``400`` and changes nothing. A valid query that matches no
            signal stops all automatic investigations. A signal that matches must still come from an enabled detection
            rule and a supported source, and reach the minimum severity. The filter is removed when Bits Security Analyst
            is turned off. It does not apply to investigations that a person or an API call starts on a specific signal.
            It does apply when you catch up on signals that were skipped because of a usage limit.
        :type query_filter: str, optional
        """
        if minimum_severity is not unset:
            kwargs["minimum_severity"] = minimum_severity
        if query_filter is not unset:
            kwargs["query_filter"] = query_filter
        super().__init__(kwargs)
