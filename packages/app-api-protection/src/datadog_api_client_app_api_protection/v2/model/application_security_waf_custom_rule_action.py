# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_action_action import (
        ApplicationSecurityWafCustomRuleActionAction,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_action_parameters import (
        ApplicationSecurityWafCustomRuleActionParameters,
    )


class ApplicationSecurityWafCustomRuleAction(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_action_action import (
            ApplicationSecurityWafCustomRuleActionAction,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_action_parameters import (
            ApplicationSecurityWafCustomRuleActionParameters,
        )

        return {
            "action": (ApplicationSecurityWafCustomRuleActionAction,),
            "parameters": (ApplicationSecurityWafCustomRuleActionParameters,),
        }

    attribute_map = {
        "action": "action",
        "parameters": "parameters",
    }

    def __init__(
        self_,
        action: ApplicationSecurityWafCustomRuleActionAction,
        parameters: Union[ApplicationSecurityWafCustomRuleActionParameters, UnsetType] = unset,
        **kwargs,
    ):
        """
        The action to take when the WAF custom rule blocks a request. Cannot be combined with ``output``.

        :param action: The type of action to take when the WAF custom rule blocks a request.
        :type action: ApplicationSecurityWafCustomRuleActionAction

        :param parameters: The parameters of the action. Required when the action is ``block_request`` or ``redirect_request``.
        :type parameters: ApplicationSecurityWafCustomRuleActionParameters, optional
        """
        if parameters is not unset:
            kwargs["parameters"] = parameters
        super().__init__(kwargs)

        self_.action = action
