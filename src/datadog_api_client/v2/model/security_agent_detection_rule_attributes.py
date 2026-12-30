# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityAgentDetectionRuleAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "eligible": (bool,),
            "enabled": (bool,),
            "name": (str,),
            "severities": ([str],),
            "sources": ([str],),
        }

    attribute_map = {
        "eligible": "eligible",
        "enabled": "enabled",
        "name": "name",
        "severities": "severities",
        "sources": "sources",
    }
    read_only_vars = {
        "eligible",
        "name",
        "severities",
        "sources",
    }

    def __init__(self_, eligible: bool, enabled: bool, name: str, severities: List[str], sources: List[str], **kwargs):
        """
        A detection rule's Bits Security Analyst setting.

        :param eligible: Whether Bits Security Analyst can investigate the rule's signals. Only an eligible rule can be turned
            on. Eligibility can change, for example when the rule is disabled.
        :type eligible: bool

        :param enabled: Whether Bits Security Analyst is turned on for the rule, as its toggle in the settings shows: ``false``
            when the toggle was never set. A rule whose toggle was never set can still be investigated. Send
            ``false`` to make sure it is not.
            Turning Bits Security Analyst off for the organization turns every rule off. Turning it on turns on
            most eligible rules of medium severity or higher; list the rules to see which ones are on.
        :type enabled: bool

        :param name: The name of the detection rule.
        :type name: str

        :param severities: The rule's distinct severities, highest first. Known values: ``critical`` , ``high`` , ``medium`` , ``low`` ,
            ``info``.
        :type severities: [str]

        :param sources: The log sources the rule's metadata names. Empty when it names none.
        :type sources: [str]
        """
        super().__init__(kwargs)

        self_.eligible = eligible
        self_.enabled = enabled
        self_.name = name
        self_.severities = severities
        self_.sources = sources
