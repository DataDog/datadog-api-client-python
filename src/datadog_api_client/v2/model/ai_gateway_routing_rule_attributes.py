# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.ai_gateway_routing_rule_fallback_status_code import (
        AiGatewayRoutingRuleFallbackStatusCode,
    )
    from datadog_api_client.v2.model.ai_gateway_routing_repair_reason import AiGatewayRoutingRepairReason
    from datadog_api_client.v2.model.ai_gateway_routing_rule_tier import AiGatewayRoutingRuleTier


class AiGatewayRoutingRuleAttributes(ModelNormal):
    validations = {
        "tiers": {
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.ai_gateway_routing_rule_fallback_status_code import (
            AiGatewayRoutingRuleFallbackStatusCode,
        )
        from datadog_api_client.v2.model.ai_gateway_routing_repair_reason import AiGatewayRoutingRepairReason
        from datadog_api_client.v2.model.ai_gateway_routing_rule_tier import AiGatewayRoutingRuleTier

        return {
            "created_at": (datetime,),
            "description": (str,),
            "display_name": (str,),
            "fallback_status_codes": ([AiGatewayRoutingRuleFallbackStatusCode],),
            "repair_reason": (AiGatewayRoutingRepairReason,),
            "route_id": (int,),
            "tiers": ([AiGatewayRoutingRuleTier],),
            "updated_at": (datetime,),
        }

    attribute_map = {
        "created_at": "created_at",
        "description": "description",
        "display_name": "display_name",
        "fallback_status_codes": "fallback_status_codes",
        "repair_reason": "repair_reason",
        "route_id": "route_id",
        "tiers": "tiers",
        "updated_at": "updated_at",
    }

    def __init__(
        self_,
        created_at: datetime,
        route_id: int,
        tiers: List[AiGatewayRoutingRuleTier],
        updated_at: datetime,
        description: Union[str, UnsetType] = unset,
        display_name: Union[str, UnsetType] = unset,
        fallback_status_codes: Union[List[AiGatewayRoutingRuleFallbackStatusCode], UnsetType] = unset,
        repair_reason: Union[AiGatewayRoutingRepairReason, UnsetType] = unset,
        **kwargs,
    ):
        """
        Routing rule configuration and metadata.

        :param created_at: Time when the resource was created.
        :type created_at: datetime

        :param description: Description of the routing rule. Absent when unset.
        :type description: str, optional

        :param display_name: Human-readable name of the routing rule. Absent when unset; show the slug instead.
        :type display_name: str, optional

        :param fallback_status_codes: Provider statuses on which a request moves on to the rule's next target, as it does for 429 and 5xx.
            Empty keeps the default behavior, where these statuses are returned to the caller. Older versions of the
            API omit it, which also means none.
        :type fallback_status_codes: [AiGatewayRoutingRuleFallbackStatusCode], optional

        :param repair_reason: A route paused with ``decision_provider_removed`` needs a replacement decision provider. A route paused with ``unsupported_ordering`` needs a supported routing order. Saving a valid routing configuration resumes the route.
        :type repair_reason: AiGatewayRoutingRepairReason, optional

        :param route_id: Stable numeric route identifier used by scoped policies and ``ai-gateway-route`` restriction policies.
        :type route_id: int

        :param tiers:
        :type tiers: [AiGatewayRoutingRuleTier]

        :param updated_at: Time when the resource was last updated.
        :type updated_at: datetime
        """
        if description is not unset:
            kwargs["description"] = description
        if display_name is not unset:
            kwargs["display_name"] = display_name
        if fallback_status_codes is not unset:
            kwargs["fallback_status_codes"] = fallback_status_codes
        if repair_reason is not unset:
            kwargs["repair_reason"] = repair_reason
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.route_id = route_id
        self_.tiers = tiers
        self_.updated_at = updated_at
