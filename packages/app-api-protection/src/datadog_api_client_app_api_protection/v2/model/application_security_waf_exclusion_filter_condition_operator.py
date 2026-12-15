# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ApplicationSecurityWafExclusionFilterConditionOperator(ModelSimple):
    """
    The operator used to match the condition inputs. Exclusion filter conditions only use `inputs`, `regex`, `list`, and `options`, so operators that need a value to compare against are not available.

    :param value: Must be one of ["match_regex", "!match_regex", "phrase_match", "!phrase_match", "exact_match", "!exact_match", "ip_match", "!ip_match", "is_xss", "is_sqli", "exists", "!exists"].
    :type value: str
    """

    allowed_values = {
        "match_regex",
        "!match_regex",
        "phrase_match",
        "!phrase_match",
        "exact_match",
        "!exact_match",
        "ip_match",
        "!ip_match",
        "is_xss",
        "is_sqli",
        "exists",
        "!exists",
    }
    MATCH_REGEX: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    NOT_MATCH_REGEX: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    PHRASE_MATCH: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    NOT_PHRASE_MATCH: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    EXACT_MATCH: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    NOT_EXACT_MATCH: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    IP_MATCH: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    NOT_IP_MATCH: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    IS_XSS: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    IS_SQLI: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    EXISTS: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]
    NOT_EXISTS: ClassVar["ApplicationSecurityWafExclusionFilterConditionOperator"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ApplicationSecurityWafExclusionFilterConditionOperator.MATCH_REGEX = (
    ApplicationSecurityWafExclusionFilterConditionOperator("match_regex")
)
ApplicationSecurityWafExclusionFilterConditionOperator.NOT_MATCH_REGEX = (
    ApplicationSecurityWafExclusionFilterConditionOperator("!match_regex")
)
ApplicationSecurityWafExclusionFilterConditionOperator.PHRASE_MATCH = (
    ApplicationSecurityWafExclusionFilterConditionOperator("phrase_match")
)
ApplicationSecurityWafExclusionFilterConditionOperator.NOT_PHRASE_MATCH = (
    ApplicationSecurityWafExclusionFilterConditionOperator("!phrase_match")
)
ApplicationSecurityWafExclusionFilterConditionOperator.EXACT_MATCH = (
    ApplicationSecurityWafExclusionFilterConditionOperator("exact_match")
)
ApplicationSecurityWafExclusionFilterConditionOperator.NOT_EXACT_MATCH = (
    ApplicationSecurityWafExclusionFilterConditionOperator("!exact_match")
)
ApplicationSecurityWafExclusionFilterConditionOperator.IP_MATCH = (
    ApplicationSecurityWafExclusionFilterConditionOperator("ip_match")
)
ApplicationSecurityWafExclusionFilterConditionOperator.NOT_IP_MATCH = (
    ApplicationSecurityWafExclusionFilterConditionOperator("!ip_match")
)
ApplicationSecurityWafExclusionFilterConditionOperator.IS_XSS = ApplicationSecurityWafExclusionFilterConditionOperator(
    "is_xss"
)
ApplicationSecurityWafExclusionFilterConditionOperator.IS_SQLI = ApplicationSecurityWafExclusionFilterConditionOperator(
    "is_sqli"
)
ApplicationSecurityWafExclusionFilterConditionOperator.EXISTS = ApplicationSecurityWafExclusionFilterConditionOperator(
    "exists"
)
ApplicationSecurityWafExclusionFilterConditionOperator.NOT_EXISTS = (
    ApplicationSecurityWafExclusionFilterConditionOperator("!exists")
)
