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
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_action import (
        ApplicationSecurityWafCustomRuleAction,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_condition import (
        ApplicationSecurityWafCustomRuleCondition,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_metadata import (
        ApplicationSecurityWafCustomRuleMetadata,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_output import (
        ApplicationSecurityWafCustomRuleOutput,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_policy import (
        ApplicationSecurityWafCustomRulePolicy,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_scope import (
        ApplicationSecurityWafCustomRuleScope,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_tags import (
        ApplicationSecurityWafCustomRuleTags,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_transformer import (
        ApplicationSecurityWafCustomRuleTransformer,
    )


class ApplicationSecurityWafCustomRuleAttributes(ModelNormal):
    validations = {
        "transformers": {
            "max_items": 10,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_action import (
            ApplicationSecurityWafCustomRuleAction,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_condition import (
            ApplicationSecurityWafCustomRuleCondition,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_metadata import (
            ApplicationSecurityWafCustomRuleMetadata,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_output import (
            ApplicationSecurityWafCustomRuleOutput,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_policy import (
            ApplicationSecurityWafCustomRulePolicy,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_scope import (
            ApplicationSecurityWafCustomRuleScope,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_tags import (
            ApplicationSecurityWafCustomRuleTags,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_transformer import (
            ApplicationSecurityWafCustomRuleTransformer,
        )

        return {
            "action": (ApplicationSecurityWafCustomRuleAction,),
            "blocking": (bool,),
            "conditions": ([ApplicationSecurityWafCustomRuleCondition],),
            "enabled": (bool,),
            "expire_at_seconds": (int,),
            "metadata": (ApplicationSecurityWafCustomRuleMetadata,),
            "name": (str,),
            "output": (ApplicationSecurityWafCustomRuleOutput,),
            "path_glob": (str,),
            "policies": ([ApplicationSecurityWafCustomRulePolicy],),
            "scope": ([ApplicationSecurityWafCustomRuleScope],),
            "tags": (ApplicationSecurityWafCustomRuleTags,),
            "transformers": ([ApplicationSecurityWafCustomRuleTransformer],),
        }

    attribute_map = {
        "action": "action",
        "blocking": "blocking",
        "conditions": "conditions",
        "enabled": "enabled",
        "expire_at_seconds": "expire_at_seconds",
        "metadata": "metadata",
        "name": "name",
        "output": "output",
        "path_glob": "path_glob",
        "policies": "policies",
        "scope": "scope",
        "tags": "tags",
        "transformers": "transformers",
    }
    read_only_vars = {
        "metadata",
    }

    def __init__(
        self_,
        blocking: bool,
        conditions: List[ApplicationSecurityWafCustomRuleCondition],
        enabled: bool,
        name: str,
        tags: ApplicationSecurityWafCustomRuleTags,
        action: Union[ApplicationSecurityWafCustomRuleAction, UnsetType] = unset,
        expire_at_seconds: Union[int, UnsetType] = unset,
        metadata: Union[ApplicationSecurityWafCustomRuleMetadata, UnsetType] = unset,
        output: Union[ApplicationSecurityWafCustomRuleOutput, UnsetType] = unset,
        path_glob: Union[str, UnsetType] = unset,
        policies: Union[List[ApplicationSecurityWafCustomRulePolicy], UnsetType] = unset,
        scope: Union[List[ApplicationSecurityWafCustomRuleScope], UnsetType] = unset,
        transformers: Union[List[ApplicationSecurityWafCustomRuleTransformer], UnsetType] = unset,
        **kwargs,
    ):
        """
        A WAF custom rule.

        :param action: The action to take when the WAF custom rule blocks a request. Cannot be combined with ``output``.
        :type action: ApplicationSecurityWafCustomRuleAction, optional

        :param blocking: Indicates whether the WAF custom rule will block the request. A ``business_logic`` rule cannot be blocking.
        :type blocking: bool

        :param conditions: Conditions for which the WAF Custom Rule will triggers, all conditions needs to match in order for the WAF
            rule to trigger.
        :type conditions: [ApplicationSecurityWafCustomRuleCondition]

        :param enabled: Indicates whether the WAF custom rule is enabled.
        :type enabled: bool

        :param expire_at_seconds: The Unix timestamp, in seconds, at which the WAF custom rule expires.
        :type expire_at_seconds: int, optional

        :param metadata: Metadata associated with the WAF Custom Rule.
        :type metadata: ApplicationSecurityWafCustomRuleMetadata, optional

        :param name: The name of the WAF custom rule. If another rule has the same name, the rule is renamed to ``<name> - N`` , with ``N`` the first number that makes the name unique.
        :type name: str

        :param output: What the WAF custom rule produces when it matches, instead of an action. Cannot be combined with ``action``.
        :type output: ApplicationSecurityWafCustomRuleOutput, optional

        :param path_glob: The path glob for the WAF custom rule.
        :type path_glob: str, optional

        :param policies: Per-policy settings of the WAF custom rule.
        :type policies: [ApplicationSecurityWafCustomRulePolicy], optional

        :param scope: The scope of the WAF custom rule.
        :type scope: [ApplicationSecurityWafCustomRuleScope], optional

        :param tags: Tags associated with the WAF Custom Rule. The concatenation of category and type will form the security
            activity field associated with the traces.
        :type tags: ApplicationSecurityWafCustomRuleTags

        :param transformers: The transformers applied to the inputs before the conditions are evaluated. At most 10.
        :type transformers: [ApplicationSecurityWafCustomRuleTransformer], optional
        """
        if action is not unset:
            kwargs["action"] = action
        if expire_at_seconds is not unset:
            kwargs["expire_at_seconds"] = expire_at_seconds
        if metadata is not unset:
            kwargs["metadata"] = metadata
        if output is not unset:
            kwargs["output"] = output
        if path_glob is not unset:
            kwargs["path_glob"] = path_glob
        if policies is not unset:
            kwargs["policies"] = policies
        if scope is not unset:
            kwargs["scope"] = scope
        if transformers is not unset:
            kwargs["transformers"] = transformers
        super().__init__(kwargs)

        self_.blocking = blocking
        self_.conditions = conditions
        self_.enabled = enabled
        self_.name = name
        self_.tags = tags
