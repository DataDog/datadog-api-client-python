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
    from datadog_api_client_ai_gateway.v2.model.ai_gateway_budget_initial_relation import AiGatewayBudgetInitialRelation


class AiGatewayBudgetInitialBinding(ModelNormal):
    validations = {
        "principals": {
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_gateway.v2.model.ai_gateway_budget_initial_relation import (
            AiGatewayBudgetInitialRelation,
        )

        return {
            "principals": ([str],),
            "relation": (AiGatewayBudgetInitialRelation,),
        }

    attribute_map = {
        "principals": "principals",
        "relation": "relation",
    }

    def __init__(self_, principals: List[str], relation: AiGatewayBudgetInitialRelation, **kwargs):
        """
        Initial View or Edit grants for a budget or template.

        :param principals: Restriction policy principals receiving this access, formatted as ``type:uuid``.
            Supported types are ``user`` , ``team`` , ``role`` , and ``org`` ; ``user`` also accepts service account IDs.
            Principals must belong to the caller's organization and may appear only once across all bindings.
            The restriction-policy service validates principals and enforces the organization's total principal limit.
        :type principals: [str]

        :param relation: View or Edit access granted to restriction policy principals.
        :type relation: AiGatewayBudgetInitialRelation
        """
        super().__init__(kwargs)

        self_.principals = principals
        self_.relation = relation
