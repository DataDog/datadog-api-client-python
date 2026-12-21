"""
Create an AI Gateway rate limit returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.ai_gateway_api import AIGatewayApi
from datadog_api_client.v2.model.ai_gateway_rate_limit_create_attributes import AiGatewayRateLimitCreateAttributes
from datadog_api_client.v2.model.ai_gateway_rate_limit_create_data import AiGatewayRateLimitCreateData
from datadog_api_client.v2.model.ai_gateway_rate_limit_create_request import AiGatewayRateLimitCreateRequest
from datadog_api_client.v2.model.ai_gateway_rate_limit_mode import AiGatewayRateLimitMode
from datadog_api_client.v2.model.ai_gateway_rate_limit_selector_entry import AiGatewayRateLimitSelectorEntry
from datadog_api_client.v2.model.ai_gateway_rate_limit_type import AiGatewayRateLimitType
from datadog_api_client.v2.model.ai_gateway_rate_limit_window_limit import AiGatewayRateLimitWindowLimit
from datadog_api_client.v2.model.ai_gateway_rate_limit_window_limit_metric import AiGatewayRateLimitWindowLimitMetric
from datadog_api_client.v2.model.ai_gateway_rate_limit_window_limit_window import AiGatewayRateLimitWindowLimitWindow
from uuid import UUID

body = AiGatewayRateLimitCreateRequest(
    data=AiGatewayRateLimitCreateData(
        attributes=AiGatewayRateLimitCreateAttributes(
            cost_microcents_per_minute=100000000,
            input_tokens_per_minute=None,
            mode=AiGatewayRateLimitMode.ALERT,
            monitor_tags=[
                "team:ml-platform",
                "env:prod",
            ],
            name="Default rate limit",
            output_tokens_per_minute=None,
            requests_per_minute=600,
            selector=[
                AiGatewayRateLimitSelectorEntry(
                    dim="user_id",
                    per_value=True,
                    values=[
                        "11111111-1111-1111-1111-111111111111",
                    ],
                ),
            ],
            team_id=UUID("00000000-0000-4000-8000-000000000002"),
            user_id=UUID("00000000-0000-4000-8000-000000000001"),
            window_limits=[
                AiGatewayRateLimitWindowLimit(
                    amount=2000000000,
                    metric=AiGatewayRateLimitWindowLimitMetric.COST,
                    window=AiGatewayRateLimitWindowLimitWindow.TWENTY_FOUR_HOURS,
                ),
            ],
        ),
        type=AiGatewayRateLimitType.RATE_LIMITS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_ai_gateway_rate_limit"] = True
with ApiClient(configuration) as api_client:
    api_instance = AIGatewayApi(api_client)
    response = api_instance.create_ai_gateway_rate_limit(body=body)

    print(response)
