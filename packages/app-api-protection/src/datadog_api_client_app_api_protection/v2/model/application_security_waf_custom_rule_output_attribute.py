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
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_condition_input_address import (
        ApplicationSecurityWafCustomRuleConditionInputAddress,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_transformer import (
        ApplicationSecurityWafCustomRuleTransformer,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_output_attribute_value import (
        ApplicationSecurityWafCustomRuleOutputAttributeValue,
    )


class ApplicationSecurityWafCustomRuleOutputAttribute(ModelNormal):
    validations = {
        "key_path": {
            "max_items": 32,
        },
        "transformers": {
            "max_items": 10,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_condition_input_address import (
            ApplicationSecurityWafCustomRuleConditionInputAddress,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_transformer import (
            ApplicationSecurityWafCustomRuleTransformer,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_output_attribute_value import (
            ApplicationSecurityWafCustomRuleOutputAttributeValue,
        )

        return {
            "address": (ApplicationSecurityWafCustomRuleConditionInputAddress,),
            "key_path": ([str],),
            "path": (str,),
            "transformers": ([ApplicationSecurityWafCustomRuleTransformer],),
            "value": (ApplicationSecurityWafCustomRuleOutputAttributeValue,),
        }

    attribute_map = {
        "address": "address",
        "key_path": "key_path",
        "path": "path",
        "transformers": "transformers",
        "value": "value",
    }

    def __init__(
        self_,
        path: str,
        address: Union[ApplicationSecurityWafCustomRuleConditionInputAddress, UnsetType] = unset,
        key_path: Union[List[str], UnsetType] = unset,
        transformers: Union[List[ApplicationSecurityWafCustomRuleTransformer], UnsetType] = unset,
        value: Union[ApplicationSecurityWafCustomRuleOutputAttributeValue, str, float, UnsetType] = unset,
        **kwargs,
    ):
        """
        An attribute added to the trace, set either to a literal ``value`` or to the request data at ``address``.

        :param address: Input from the request on which the condition should apply.
        :type address: ApplicationSecurityWafCustomRuleConditionInputAddress, optional

        :param key_path: The path to a specific value inside the request data.
        :type key_path: [str], optional

        :param path: The attribute path in the trace, in dot notation.
        :type path: str

        :param transformers: The transformers applied to the request data. At most 10.
        :type transformers: [ApplicationSecurityWafCustomRuleTransformer], optional

        :param value: A literal value, string or number.
        :type value: ApplicationSecurityWafCustomRuleOutputAttributeValue, optional
        """
        if address is not unset:
            kwargs["address"] = address
        if key_path is not unset:
            kwargs["key_path"] = key_path
        if transformers is not unset:
            kwargs["transformers"] = transformers
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)

        self_.path = path
