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
    from datadog_api_client.v2.model.configuration_policy_policy_type import ConfigurationPolicyPolicyType
    from datadog_api_client.v2.model.configuration_policy_scope import ConfigurationPolicyScope


class ConfigurationPolicyRequestAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_policy_type import ConfigurationPolicyPolicyType
        from datadog_api_client.v2.model.configuration_policy_scope import ConfigurationPolicyScope

        return {
            "enabled": (bool,),
            "enforced": (bool,),
            "policy_type": (ConfigurationPolicyPolicyType,),
            "scope": (ConfigurationPolicyScope,),
        }

    attribute_map = {
        "enabled": "enabled",
        "enforced": "enforced",
        "policy_type": "policy_type",
        "scope": "scope",
    }

    def __init__(
        self_,
        enabled: bool,
        enforced: bool,
        policy_type: ConfigurationPolicyPolicyType,
        scope: ConfigurationPolicyScope,
        **kwargs,
    ):
        """
        Attributes for creating or replacing a configuration policy. Every attribute is required; ``false`` and ``0`` are valid values.

        :param enabled: Whether the configuration policy is evaluated.
        :type enabled: bool

        :param enforced: Whether the configuration policy blocks notification rule changes that would break it. When ``false`` , the policy only warns.
        :type enforced: bool

        :param policy_type: The kind of requirement the configuration policy enforces. ``notification_profile`` checks responders' notification rules.
        :type policy_type: ConfigurationPolicyPolicyType

        :param scope: The notification requirement. A responder satisfies it with at least one notification rule for ``urgency`` that uses ``channel`` and notifies within ``max_delay_minutes``.
        :type scope: ConfigurationPolicyScope
        """
        super().__init__(kwargs)

        self_.enabled = enabled
        self_.enforced = enforced
        self_.policy_type = policy_type
        self_.scope = scope
