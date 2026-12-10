"""
Create an AI Gateway routing rule returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.ai_gateway_api import AIGatewayApi
from datadog_api_client.v2.model.ai_gateway_nullable_routing_rule_tier_ordering import (
    AiGatewayNullableRoutingRuleTierOrdering,
)
from datadog_api_client.v2.model.ai_gateway_provider_initial_binding import AiGatewayProviderInitialBinding
from datadog_api_client.v2.model.ai_gateway_provider_initial_binding_relation import (
    AiGatewayProviderInitialBindingRelation,
)
from datadog_api_client.v2.model.ai_gateway_routing_classifier_request import AiGatewayRoutingClassifierRequest
from datadog_api_client.v2.model.ai_gateway_routing_reasoning_level import AiGatewayRoutingReasoningLevel
from datadog_api_client.v2.model.ai_gateway_routing_rule_create_attributes import AiGatewayRoutingRuleCreateAttributes
from datadog_api_client.v2.model.ai_gateway_routing_rule_create_data import AiGatewayRoutingRuleCreateData
from datadog_api_client.v2.model.ai_gateway_routing_rule_create_request import AiGatewayRoutingRuleCreateRequest
from datadog_api_client.v2.model.ai_gateway_routing_rule_fallback_status_code import (
    AiGatewayRoutingRuleFallbackStatusCode,
)
from datadog_api_client.v2.model.ai_gateway_routing_rule_target_request import AiGatewayRoutingRuleTargetRequest
from datadog_api_client.v2.model.ai_gateway_routing_rule_target_type import AiGatewayRoutingRuleTargetType
from datadog_api_client.v2.model.ai_gateway_routing_rule_tier_request import AiGatewayRoutingRuleTierRequest
from datadog_api_client.v2.model.ai_gateway_routing_rule_type import AiGatewayRoutingRuleType

body = AiGatewayRoutingRuleCreateRequest(
    data=AiGatewayRoutingRuleCreateData(
        attributes=AiGatewayRoutingRuleCreateAttributes(
            description="Routes coding traffic to the fastest available model.",
            display_name="Coding fallback",
            fallback_status_codes=[
                AiGatewayRoutingRuleFallbackStatusCode.BAD_REQUEST,
            ],
            initial_bindings=[
                AiGatewayProviderInitialBinding(
                    principals=[
                        "org:11111111-1111-1111-1111-111111111111",
                    ],
                    relation=AiGatewayProviderInitialBindingRelation.VIEWER,
                ),
            ],
            slug="coding",
            tiers=[
                AiGatewayRoutingRuleTierRequest(
                    classifier=AiGatewayRoutingClassifierRequest(
                        confidence_threshold=0.5,
                        context="Requests come from engineers.",
                        model="gpt-6-luna",
                        provider="openai",
                    ),
                    ordering=AiGatewayNullableRoutingRuleTierOrdering.CONFIGURED,
                    targets=[
                        AiGatewayRoutingRuleTargetRequest(
                            default=False,
                            id=901,
                            model="gpt-5.2-codex",
                            model_id=101,
                            provider="prod-us",
                            reasoning_level=AiGatewayRoutingReasoningLevel.MEDIUM,
                            rubric="Short factual questions.",
                            slug="coding-fallback",
                            type=AiGatewayRoutingRuleTargetType.MODEL,
                            weight=70,
                        ),
                    ],
                ),
            ],
        ),
        type=AiGatewayRoutingRuleType.ROUTING_RULES,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_ai_gateway_routing_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = AIGatewayApi(api_client)
    response = api_instance.create_ai_gateway_routing_rule(body=body)

    print(response)
