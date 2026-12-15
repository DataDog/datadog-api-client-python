# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_error import (
        SecurityIaCCustomRuleValidationError,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_finding import (
        SecurityIaCCustomRuleValidationFinding,
    )


class SecurityIaCCustomRuleValidationResultAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_error import (
            SecurityIaCCustomRuleValidationError,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_finding import (
            SecurityIaCCustomRuleValidationFinding,
        )

        return {
            "errors": ([SecurityIaCCustomRuleValidationError],),
            "findings": ([SecurityIaCCustomRuleValidationFinding],),
            "is_valid": (bool,),
        }

    attribute_map = {
        "errors": "errors",
        "findings": "findings",
        "is_valid": "is_valid",
    }

    def __init__(
        self_,
        errors: List[SecurityIaCCustomRuleValidationError],
        findings: List[SecurityIaCCustomRuleValidationFinding],
        is_valid: bool,
        **kwargs,
    ):
        """
        The outcome of the validation.

        :param errors: The compilation and runtime errors, ordered by position. Empty when the rule is valid.
        :type errors: [SecurityIaCCustomRuleValidationError]

        :param findings: The resources of ``sample_file`` that the rule detects. Empty when the request has no ``sample_file`` , or when the rule matches nothing.
        :type findings: [SecurityIaCCustomRuleValidationFinding]

        :param is_valid: ``true`` when the rule compiles, and runs on ``sample_file`` without errors when the request has one.
            ``false`` when ``errors`` isn't empty.
        :type is_valid: bool
        """
        super().__init__(kwargs)

        self_.errors = errors
        self_.findings = findings
        self_.is_valid = is_valid
