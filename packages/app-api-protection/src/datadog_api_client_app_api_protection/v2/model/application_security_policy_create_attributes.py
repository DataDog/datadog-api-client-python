# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_app_api_protection.v2.model.application_security_policy_protection_preset import (
        ApplicationSecurityPolicyProtectionPreset,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_policy_rule_override import (
        ApplicationSecurityPolicyRuleOverride,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_policy_ruleset_override import (
        ApplicationSecurityPolicyRulesetOverride,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_policy_scope import (
        ApplicationSecurityPolicyScope,
    )


class ApplicationSecurityPolicyCreateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_app_api_protection.v2.model.application_security_policy_protection_preset import (
            ApplicationSecurityPolicyProtectionPreset,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_policy_rule_override import (
            ApplicationSecurityPolicyRuleOverride,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_policy_ruleset_override import (
            ApplicationSecurityPolicyRulesetOverride,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_policy_scope import (
            ApplicationSecurityPolicyScope,
        )

        return {
            "based_on": (str,),
            "description": (str,),
            "is_default": (bool,),
            "name": (str,),
            "protection_presets": ([ApplicationSecurityPolicyProtectionPreset],),
            "rules": ([ApplicationSecurityPolicyRuleOverride],),
            "rulesets": ([ApplicationSecurityPolicyRulesetOverride],),
            "scope": ([ApplicationSecurityPolicyScope],),
            "version": (int,),
        }

    attribute_map = {
        "based_on": "basedOn",
        "description": "description",
        "is_default": "isDefault",
        "name": "name",
        "protection_presets": "protectionPresets",
        "rules": "rules",
        "rulesets": "rulesets",
        "scope": "scope",
        "version": "version",
    }

    def __init__(
        self_,
        based_on: str,
        description: str,
        name: str,
        is_default: Union[bool, UnsetType] = unset,
        protection_presets: Union[List[ApplicationSecurityPolicyProtectionPreset], UnsetType] = unset,
        rules: Union[List[ApplicationSecurityPolicyRuleOverride], UnsetType] = unset,
        rulesets: Union[List[ApplicationSecurityPolicyRulesetOverride], UnsetType] = unset,
        scope: Union[List[ApplicationSecurityPolicyScope], UnsetType] = unset,
        version: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Create a new WAF policy.

        :param based_on: When creating a new policy, clone the policy indicated by this identifier. The new policy copies the base policy's protection presets. For a custom base policy, it also copies the description, version, and rule overrides. Fields sent in the request override the copied values. The base policy's scope is not copied. An unknown identifier returns a ``404`` error.
        :type based_on: str

        :param description: Description of the WAF policy.
        :type description: str

        :param is_default: Make this policy the default policy. The default policy is applied to
            every service not specifically assigned to another policy.
        :type is_default: bool, optional

        :param name: The name of the WAF policy.
        :type name: str

        :param protection_presets: Presets enabled on this policy. Unknown presets are ignored.
        :type protection_presets: [ApplicationSecurityPolicyProtectionPreset], optional

        :param rules: Rule overrides applied by the policy.
        :type rules: [ApplicationSecurityPolicyRuleOverride], optional

        :param rulesets: Deprecated: Ruleset overrides. Use ``protectionPresets`` instead. **Deprecated**.
        :type rulesets: [ApplicationSecurityPolicyRulesetOverride], optional

        :param scope: The scope of the WAF policy.
        :type scope: [ApplicationSecurityPolicyScope], optional

        :param version: Version of the WAF ruleset maintained by Datadog used by this policy. ``0`` , the default, uses the latest release. A negative value returns a ``400`` error.
        :type version: int, optional
        """
        if is_default is not unset:
            kwargs["is_default"] = is_default
        if protection_presets is not unset:
            kwargs["protection_presets"] = protection_presets
        if rules is not unset:
            kwargs["rules"] = rules
        if rulesets is not unset:
            kwargs["rulesets"] = rulesets
        if scope is not unset:
            kwargs["scope"] = scope
        if version is not unset:
            kwargs["version"] = version
        super().__init__(kwargs)

        self_.based_on = based_on
        self_.description = description
        self_.name = name
