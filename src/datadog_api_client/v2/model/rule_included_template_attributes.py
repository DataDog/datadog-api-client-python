# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class RuleIncludedTemplateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "policy_definition": (str,),
            "policy_type": (str,),
        }

    attribute_map = {
        "policy_definition": "policy_definition",
        "policy_type": "policy_type",
    }

    def __init__(
        self_, policy_definition: Union[str, UnsetType] = unset, policy_type: Union[str, UnsetType] = unset, **kwargs
    ):
        """
        Attributes of a built-in rule template.

        :param policy_definition: The default DDSQL query of the built-in rule.
        :type policy_definition: str, optional

        :param policy_type: How the built-in rule is evaluated by default.
        :type policy_type: str, optional
        """
        if policy_definition is not unset:
            kwargs["policy_definition"] = policy_definition
        if policy_type is not unset:
            kwargs["policy_type"] = policy_type
        super().__init__(kwargs)
