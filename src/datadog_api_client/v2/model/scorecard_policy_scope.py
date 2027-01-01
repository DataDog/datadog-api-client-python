# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.scorecard_policy_scope_entry import ScorecardPolicyScopeEntry


class ScorecardPolicyScope(ModelNormal):
    validations = {
        "scopes": {
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.scorecard_policy_scope_entry import ScorecardPolicyScopeEntry

        return {
            "scopes": ([ScorecardPolicyScopeEntry],),
        }

    attribute_map = {
        "scopes": "scopes",
    }

    def __init__(self_, scopes: List[ScorecardPolicyScopeEntry], **kwargs):
        """
        The entities a rule or campaign applies to, as one entity query per kind. Replaces ``scope_query`` on rules and ``entity_scope`` on campaigns; do not send both.

        :param scopes: One entry per entity kind. Each kind can appear only once.
        :type scopes: [ScorecardPolicyScopeEntry]
        """
        super().__init__(kwargs)

        self_.scopes = scopes
