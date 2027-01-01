# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.scorecard_policy_scope_entry import ScorecardPolicyScopeEntry


class ScorecardIncludedPolicyScopeAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.scorecard_policy_scope_entry import ScorecardPolicyScopeEntry

        return {
            "scopes": ([ScorecardPolicyScopeEntry],),
            "supported_kinds": ([str],),
        }

    attribute_map = {
        "scopes": "scopes",
        "supported_kinds": "supported_kinds",
    }

    def __init__(
        self_,
        scopes: Union[List[ScorecardPolicyScopeEntry], UnsetType] = unset,
        supported_kinds: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a policy scope.

        :param scopes: One entry per entity kind.
        :type scopes: [ScorecardPolicyScopeEntry], optional

        :param supported_kinds: The entity kinds the scope can use. Set only on built-in rules, which cannot be scoped to other kinds.
        :type supported_kinds: [str], optional
        """
        if scopes is not unset:
            kwargs["scopes"] = scopes
        if supported_kinds is not unset:
            kwargs["supported_kinds"] = supported_kinds
        super().__init__(kwargs)
