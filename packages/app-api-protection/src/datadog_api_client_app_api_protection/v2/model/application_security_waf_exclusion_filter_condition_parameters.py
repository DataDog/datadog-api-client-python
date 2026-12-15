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
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_exclusion_filter_input import (
        ApplicationSecurityWafExclusionFilterInput,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_condition_options import (
        ApplicationSecurityWafCustomRuleConditionOptions,
    )


class ApplicationSecurityWafExclusionFilterConditionParameters(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_exclusion_filter_input import (
            ApplicationSecurityWafExclusionFilterInput,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_condition_options import (
            ApplicationSecurityWafCustomRuleConditionOptions,
        )

        return {
            "inputs": ([ApplicationSecurityWafExclusionFilterInput],),
            "list": ([str],),
            "options": (ApplicationSecurityWafCustomRuleConditionOptions,),
            "regex": (str,),
        }

    attribute_map = {
        "inputs": "inputs",
        "list": "list",
        "options": "options",
        "regex": "regex",
    }

    def __init__(
        self_,
        inputs: List[ApplicationSecurityWafExclusionFilterInput],
        list: Union[List[str], UnsetType] = unset,
        options: Union[ApplicationSecurityWafCustomRuleConditionOptions, UnsetType] = unset,
        regex: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The parameters of an exclusion filter condition.

        :param inputs: The request inputs on which the condition is evaluated.
        :type inputs: [ApplicationSecurityWafExclusionFilterInput]

        :param list: The values used by list operators such as ``phrase_match`` , ``exact_match`` , and ``ip_match``.
        :type list: [str], optional

        :param options: Options for the operator of this condition.
        :type options: ApplicationSecurityWafCustomRuleConditionOptions, optional

        :param regex: The regular expression used by the ``match_regex`` and ``!match_regex`` operators.
        :type regex: str, optional
        """
        if list is not unset:
            kwargs["list"] = list
        if options is not unset:
            kwargs["options"] = options
        if regex is not unset:
            kwargs["regex"] = regex
        super().__init__(kwargs)

        self_.inputs = inputs
