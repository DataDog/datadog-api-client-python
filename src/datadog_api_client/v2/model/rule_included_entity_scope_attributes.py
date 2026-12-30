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


class RuleIncludedEntityScopeAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "active": (str,),
            "custom": (str,),
            "required": (str,),
        }

    attribute_map = {
        "active": "active",
        "custom": "custom",
        "required": "required",
    }

    def __init__(
        self_,
        active: Union[str, UnsetType] = unset,
        custom: Union[str, UnsetType] = unset,
        required: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a legacy rule scope.

        :param active: The scope query the rule uses.
        :type active: str, optional

        :param custom: The scope query set on the rule.
        :type custom: str, optional

        :param required: The scope query that a built-in rule always applies.
        :type required: str, optional
        """
        if active is not unset:
            kwargs["active"] = active
        if custom is not unset:
            kwargs["custom"] = custom
        if required is not unset:
            kwargs["required"] = required
        super().__init__(kwargs)
