# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class GetMultipleRulesetsRequestDataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "include_testing_rules": (bool,),
            "include_tests": (bool,),
            "rulesets": ([str],),
        }

    attribute_map = {
        "include_testing_rules": "include_testing_rules",
        "include_tests": "include_tests",
        "rulesets": "rulesets",
    }

    def __init__(
        self_,
        include_testing_rules: Union[bool, UnsetType] = unset,
        include_tests: Union[bool, UnsetType] = unset,
        rulesets: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        The request attributes for fetching multiple rulesets, specifying which rulesets to retrieve and what data to include.

        :param include_testing_rules: When true, rules that are available in testing mode are included in the response.
        :type include_testing_rules: bool, optional

        :param include_tests: When true, test cases associated with each rule are included in the response.
        :type include_tests: bool, optional

        :param rulesets: The list of ruleset names to retrieve.
        :type rulesets: [str], optional
        """
        if include_testing_rules is not unset:
            kwargs["include_testing_rules"] = include_testing_rules
        if include_tests is not unset:
            kwargs["include_tests"] = include_tests
        if rulesets is not unset:
            kwargs["rulesets"] = rulesets
        super().__init__(kwargs)
