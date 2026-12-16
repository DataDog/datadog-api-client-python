"""
Create a telemetry quota returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.governance_console_api import GovernanceConsoleApi
from datadog_api_client.v2.model.telemetry_quota_create_attributes import TelemetryQuotaCreateAttributes
from datadog_api_client.v2.model.telemetry_quota_create_data import TelemetryQuotaCreateData
from datadog_api_client.v2.model.telemetry_quota_create_request import TelemetryQuotaCreateRequest
from datadog_api_client.v2.model.telemetry_quota_granularity import TelemetryQuotaGranularity
from datadog_api_client.v2.model.telemetry_quota_notification_threshold import TelemetryQuotaNotificationThreshold
from datadog_api_client.v2.model.telemetry_quota_origin import TelemetryQuotaOrigin
from datadog_api_client.v2.model.telemetry_quota_type import TelemetryQuotaType

body = TelemetryQuotaCreateRequest(
    data=TelemetryQuotaCreateData(
        type=TelemetryQuotaType.TELEMETRY_QUOTA,
        attributes=TelemetryQuotaCreateAttributes(
            origin=TelemetryQuotaOrigin.SPANS,
            name="Example-Governance-Console",
            limit=1000000000000,
            granularity=TelemetryQuotaGranularity.MONTHLY,
            enabled=False,
            notification_thresholds=[
                TelemetryQuotaNotificationThreshold(
                    threshold=90,
                    targets=[
                        "@test@example.com",
                    ],
                ),
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_telemetry_quota"] = True
with ApiClient(configuration) as api_client:
    api_instance = GovernanceConsoleApi(api_client)
    response = api_instance.create_telemetry_quota(body=body)

    print(response)
