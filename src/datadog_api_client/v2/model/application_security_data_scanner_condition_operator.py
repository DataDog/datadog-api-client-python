# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ApplicationSecurityDataScannerConditionOperator(ModelSimple):
    """
    The operator used to match the parameter name (`key`) or value (`value`) of an API request or response.
        - `match_regex`: matches when the regular expression in `parameters.regex` matches.
        - `match_regex_with_checksum`: matches when the regular expression in `parameters.regex` matches
          and the match also passes a checksum validation.
        - `phrase_match`: matches when one of the phrases in `parameters.list` is found.
        - `exact_match`: matches when the scanned string is exactly one of the strings in `parameters.list`.

    :param value: Must be one of ["match_regex", "match_regex_with_checksum", "phrase_match", "exact_match"].
    :type value: str
    """

    allowed_values = {
        "match_regex",
        "match_regex_with_checksum",
        "phrase_match",
        "exact_match",
    }
    MATCH_REGEX: ClassVar["ApplicationSecurityDataScannerConditionOperator"]
    MATCH_REGEX_WITH_CHECKSUM: ClassVar["ApplicationSecurityDataScannerConditionOperator"]
    PHRASE_MATCH: ClassVar["ApplicationSecurityDataScannerConditionOperator"]
    EXACT_MATCH: ClassVar["ApplicationSecurityDataScannerConditionOperator"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ApplicationSecurityDataScannerConditionOperator.MATCH_REGEX = ApplicationSecurityDataScannerConditionOperator(
    "match_regex"
)
ApplicationSecurityDataScannerConditionOperator.MATCH_REGEX_WITH_CHECKSUM = (
    ApplicationSecurityDataScannerConditionOperator("match_regex_with_checksum")
)
ApplicationSecurityDataScannerConditionOperator.PHRASE_MATCH = ApplicationSecurityDataScannerConditionOperator(
    "phrase_match"
)
ApplicationSecurityDataScannerConditionOperator.EXACT_MATCH = ApplicationSecurityDataScannerConditionOperator(
    "exact_match"
)
