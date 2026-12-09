# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


class SecurityAgentRuleActivationAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "compatible": (bool,),
            "enabled": (bool,),
            "rule_type": (str,),
            "updated_at": (datetime, none_type),
        }

    attribute_map = {
        "compatible": "compatible",
        "enabled": "enabled",
        "rule_type": "rule_type",
        "updated_at": "updated_at",
    }
    read_only_vars = {
        "compatible",
        "rule_type",
        "updated_at",
    }

    def __init__(
        self_,
        compatible: bool,
        enabled: bool,
        rule_type: str,
        updated_at: Union[datetime, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Activation status and compatibility metadata for a Cloud SIEM detection rule.

        :param compatible: Whether this detection rule is compatible with Bits Security Analyst.
        :type compatible: bool

        :param enabled: Whether Bits Security Analyst investigations are enabled for this detection rule.
        :type enabled: bool

        :param rule_type: Cloud SIEM rule type (for example, ``log_detection`` or ``signal_correlation`` ), or an empty string when the rule type is not available.
        :type rule_type: str

        :param updated_at: Timestamp when the activation state was last modified, or ``null`` if never explicitly configured.
        :type updated_at: datetime, none_type, optional
        """
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        super().__init__(kwargs)

        self_.compatible = compatible
        self_.enabled = enabled
        self_.rule_type = rule_type
