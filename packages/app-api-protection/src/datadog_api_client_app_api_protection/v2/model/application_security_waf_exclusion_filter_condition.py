# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_exclusion_filter_condition_operator import (
        ApplicationSecurityWafExclusionFilterConditionOperator,
    )
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_exclusion_filter_condition_parameters import (
        ApplicationSecurityWafExclusionFilterConditionParameters,
    )


class ApplicationSecurityWafExclusionFilterCondition(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_exclusion_filter_condition_operator import (
            ApplicationSecurityWafExclusionFilterConditionOperator,
        )
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_exclusion_filter_condition_parameters import (
            ApplicationSecurityWafExclusionFilterConditionParameters,
        )

        return {
            "operator": (ApplicationSecurityWafExclusionFilterConditionOperator,),
            "parameters": (ApplicationSecurityWafExclusionFilterConditionParameters,),
        }

    attribute_map = {
        "operator": "operator",
        "parameters": "parameters",
    }

    def __init__(
        self_,
        operator: ApplicationSecurityWafExclusionFilterConditionOperator,
        parameters: ApplicationSecurityWafExclusionFilterConditionParameters,
        **kwargs,
    ):
        """
        A condition on the request matched by the exclusion filter.

        :param operator: The operator used to match the condition inputs. Exclusion filter conditions only use ``inputs`` , ``regex`` , ``list`` , and ``options`` , so operators that need a value to compare against are not available.
        :type operator: ApplicationSecurityWafExclusionFilterConditionOperator

        :param parameters: The parameters of an exclusion filter condition.
        :type parameters: ApplicationSecurityWafExclusionFilterConditionParameters
        """
        super().__init__(kwargs)

        self_.operator = operator
        self_.parameters = parameters
