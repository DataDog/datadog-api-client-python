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
    from datadog_api_client.v2.model.application_security_data_scanner_condition_operator import (
        ApplicationSecurityDataScannerConditionOperator,
    )
    from datadog_api_client.v2.model.application_security_data_scanner_condition_parameters import (
        ApplicationSecurityDataScannerConditionParameters,
    )


class ApplicationSecurityDataScannerCondition(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.application_security_data_scanner_condition_operator import (
            ApplicationSecurityDataScannerConditionOperator,
        )
        from datadog_api_client.v2.model.application_security_data_scanner_condition_parameters import (
            ApplicationSecurityDataScannerConditionParameters,
        )

        return {
            "operator": (ApplicationSecurityDataScannerConditionOperator,),
            "parameters": (ApplicationSecurityDataScannerConditionParameters,),
        }

    attribute_map = {
        "operator": "operator",
        "parameters": "parameters",
    }

    def __init__(
        self_,
        operator: ApplicationSecurityDataScannerConditionOperator,
        parameters: ApplicationSecurityDataScannerConditionParameters,
        **kwargs,
    ):
        """
        A condition matched by an API data scanner.

        :param operator: The operator used to match the parameter name ( ``key`` ) or value ( ``value`` ) of an API request or response.

            * ``match_regex`` : matches when the regular expression in ``parameters.regex`` matches.
            * ``match_regex_with_checksum`` : matches when the regular expression in ``parameters.regex`` matches
              and the match also passes a checksum validation.
            * ``phrase_match`` : matches when one of the phrases in ``parameters.list`` is found.
            * ``exact_match`` : matches when the scanned string is exactly one of the strings in ``parameters.list``.
        :type operator: ApplicationSecurityDataScannerConditionOperator

        :param parameters: The parameters of an API data scanner condition. ``regex`` is required by the ``match_regex``
            and ``match_regex_with_checksum`` operators, and ``list`` by the ``phrase_match`` and ``exact_match`` operators.
        :type parameters: ApplicationSecurityDataScannerConditionParameters
        """
        super().__init__(kwargs)

        self_.operator = operator
        self_.parameters = parameters
