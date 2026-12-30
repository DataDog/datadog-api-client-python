# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.configuration_policy_policy_type import ConfigurationPolicyPolicyType
    from datadog_api_client.v2.model.configuration_policy_scope import ConfigurationPolicyScope


class ConfigurationPolicyAttributes(ModelNormal):
    validations = {
        "compliance_score": {
            "inclusive_maximum": 1,
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_policy_type import ConfigurationPolicyPolicyType
        from datadog_api_client.v2.model.configuration_policy_scope import ConfigurationPolicyScope

        return {
            "compliance_score": (float,),
            "enabled": (bool,),
            "enforced": (bool,),
            "evaluated_at": (datetime,),
            "policy_type": (ConfigurationPolicyPolicyType,),
            "scope": (ConfigurationPolicyScope,),
        }

    attribute_map = {
        "compliance_score": "compliance_score",
        "enabled": "enabled",
        "enforced": "enforced",
        "evaluated_at": "evaluated_at",
        "policy_type": "policy_type",
        "scope": "scope",
    }

    def __init__(
        self_,
        compliance_score: float,
        enabled: bool,
        enforced: bool,
        policy_type: ConfigurationPolicyPolicyType,
        scope: ConfigurationPolicyScope,
        evaluated_at: Union[datetime, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a configuration policy.

        :param compliance_score: The share of responders the policy applies to who comply with it, from ``0`` to ``1`` , as of the last evaluation. Policies that have not been evaluated yet report ``1``.
        :type compliance_score: float

        :param enabled: Whether the configuration policy is evaluated.
        :type enabled: bool

        :param enforced: Whether the configuration policy blocks notification rule changes that would break it. When ``false`` , the policy only warns.
        :type enforced: bool

        :param evaluated_at: When responders were last evaluated against the configuration policy.
        :type evaluated_at: datetime, optional

        :param policy_type: The kind of requirement the configuration policy enforces. ``notification_profile`` checks responders' notification rules.
        :type policy_type: ConfigurationPolicyPolicyType

        :param scope: The notification requirement. A responder satisfies it with at least one notification rule for ``urgency`` that uses ``channel`` and notifies within ``max_delay_minutes``.
        :type scope: ConfigurationPolicyScope
        """
        if evaluated_at is not unset:
            kwargs["evaluated_at"] = evaluated_at
        super().__init__(kwargs)

        self_.compliance_score = compliance_score
        self_.enabled = enabled
        self_.enforced = enforced
        self_.policy_type = policy_type
        self_.scope = scope
