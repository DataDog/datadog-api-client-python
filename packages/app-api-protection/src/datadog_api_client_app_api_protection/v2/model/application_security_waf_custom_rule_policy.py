# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ApplicationSecurityWafCustomRulePolicy(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "blocking": (bool,),
            "enabled": (bool,),
            "policy_id": (str,),
        }

    attribute_map = {
        "blocking": "blocking",
        "enabled": "enabled",
        "policy_id": "policy_id",
    }

    def __init__(
        self_,
        policy_id: str,
        blocking: Union[bool, UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        The settings of the WAF custom rule in a WAF policy.

        :param blocking: Indicates whether the WAF custom rule blocks requests in this policy.
        :type blocking: bool, optional

        :param enabled: Indicates whether the WAF custom rule is enabled in this policy.
        :type enabled: bool, optional

        :param policy_id: The identifier of an existing WAF policy. Creating a WAF custom rule with an unknown identifier returns a ``404`` error. Updating an existing WAF custom rule does not check the identifier.
        :type policy_id: str
        """
        if blocking is not unset:
            kwargs["blocking"] = blocking
        if enabled is not unset:
            kwargs["enabled"] = enabled
        super().__init__(kwargs)

        self_.policy_id = policy_id
