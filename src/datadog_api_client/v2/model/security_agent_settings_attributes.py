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
    from datadog_api_client.v2.model.security_agent_grouping_settings import SecurityAgentGroupingSettings


class SecurityAgentSettingsAttributes(ModelNormal):
    validations = {
        "benign_noise_threshold": {
            "inclusive_minimum": 1,
        },
        "min_filtered_pct": {
            "inclusive_maximum": 100,
            "inclusive_minimum": 1,
        },
        "min_severity": {
            "inclusive_maximum": 4,
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_grouping_settings import SecurityAgentGroupingSettings

        return {
            "activated": (bool,),
            "benign_noise_threshold": (int,),
            "filter_query": (str,),
            "grouping_settings": (SecurityAgentGroupingSettings,),
            "is_standalone": (bool,),
            "min_filtered_pct": (int,),
            "min_severity": (int,),
        }

    attribute_map = {
        "activated": "activated",
        "benign_noise_threshold": "benign_noise_threshold",
        "filter_query": "filter_query",
        "grouping_settings": "grouping_settings",
        "is_standalone": "is_standalone",
        "min_filtered_pct": "min_filtered_pct",
        "min_severity": "min_severity",
    }

    def __init__(
        self_,
        activated: bool,
        benign_noise_threshold: int,
        filter_query: str,
        grouping_settings: SecurityAgentGroupingSettings,
        is_standalone: bool,
        min_filtered_pct: int,
        min_severity: int,
        **kwargs,
    ):
        """
        Organization settings for Bits Security Analyst.

        :param activated: Whether Bits Security Analyst investigations are enabled for the organization.
        :type activated: bool

        :param benign_noise_threshold: Minimum count of prior benign investigations before suggesting rule tuning ( ``>= 1`` ).
        :type benign_noise_threshold: int

        :param filter_query: Optional signal filter query limiting which signals Bits Security Analyst investigates.
        :type filter_query: str

        :param grouping_settings: Signal grouping configuration for Bits Security Analyst investigations.
        :type grouping_settings: SecurityAgentGroupingSettings

        :param is_standalone: Whether Bits Security Analyst runs in standalone mode.
        :type is_standalone: bool

        :param min_filtered_pct: Minimum percentage of signals filtered before suggesting a rule tuning adjustment ( ``1`` to ``100`` ).
        :type min_filtered_pct: int

        :param min_severity: Minimum Cloud SIEM signal severity investigated by Bits Security Analyst
            ( ``0`` = info, ``1`` = low, ``2`` = medium, ``3`` = high, ``4`` = critical).
        :type min_severity: int
        """
        super().__init__(kwargs)

        self_.activated = activated
        self_.benign_noise_threshold = benign_noise_threshold
        self_.filter_query = filter_query
        self_.grouping_settings = grouping_settings
        self_.is_standalone = is_standalone
        self_.min_filtered_pct = min_filtered_pct
        self_.min_severity = min_severity
