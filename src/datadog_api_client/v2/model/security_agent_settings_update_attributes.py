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
    from datadog_api_client.v2.model.security_agent_grouping_settings import SecurityAgentGroupingSettings


class SecurityAgentSettingsUpdateAttributes(ModelNormal):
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
        activated: Union[bool, UnsetType] = unset,
        benign_noise_threshold: Union[int, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        grouping_settings: Union[SecurityAgentGroupingSettings, UnsetType] = unset,
        is_standalone: Union[bool, UnsetType] = unset,
        min_filtered_pct: Union[int, UnsetType] = unset,
        min_severity: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes to partially update on Bits Security Analyst organization settings.

        :param activated: Enable or pause Bits Security Analyst investigations. Activation does not auto-enable rules; pausing is
            non-destructive and preserves existing rule activations, filter query, and minimum severity.
        :type activated: bool, optional

        :param benign_noise_threshold: Minimum count of prior benign investigations before suggesting rule tuning ( ``>= 1`` ).
        :type benign_noise_threshold: int, optional

        :param filter_query: Signal filter query limiting which signals Bits Security Analyst investigates.
        :type filter_query: str, optional

        :param grouping_settings: Signal grouping configuration for Bits Security Analyst investigations.
        :type grouping_settings: SecurityAgentGroupingSettings, optional

        :param is_standalone: Whether Bits Security Analyst runs in standalone mode.
        :type is_standalone: bool, optional

        :param min_filtered_pct: Minimum percentage of signals filtered before suggesting a rule tuning adjustment ( ``1`` to ``100`` ).
        :type min_filtered_pct: int, optional

        :param min_severity: Minimum Cloud SIEM signal severity investigated by Bits Security Analyst
            ( ``0`` = info, ``1`` = low, ``2`` = medium, ``3`` = high, ``4`` = critical).
        :type min_severity: int, optional
        """
        if activated is not unset:
            kwargs["activated"] = activated
        if benign_noise_threshold is not unset:
            kwargs["benign_noise_threshold"] = benign_noise_threshold
        if filter_query is not unset:
            kwargs["filter_query"] = filter_query
        if grouping_settings is not unset:
            kwargs["grouping_settings"] = grouping_settings
        if is_standalone is not unset:
            kwargs["is_standalone"] = is_standalone
        if min_filtered_pct is not unset:
            kwargs["min_filtered_pct"] = min_filtered_pct
        if min_severity is not unset:
            kwargs["min_severity"] = min_severity
        super().__init__(kwargs)
