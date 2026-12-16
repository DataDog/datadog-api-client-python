"""
Update a telemetry quota returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.governance_console_api import GovernanceConsoleApi
from datadog_api_client.v2.model.telemetry_quota_notification_threshold import TelemetryQuotaNotificationThreshold
from datadog_api_client.v2.model.telemetry_quota_type import TelemetryQuotaType
from datadog_api_client.v2.model.telemetry_quota_update_attributes import TelemetryQuotaUpdateAttributes
from datadog_api_client.v2.model.telemetry_quota_update_data import TelemetryQuotaUpdateData
from datadog_api_client.v2.model.telemetry_quota_update_request import TelemetryQuotaUpdateRequest

# there is a valid "telemetry_quota" in the system
TELEMETRY_QUOTA_DATA_ID = environ["TELEMETRY_QUOTA_DATA_ID"]

body = TelemetryQuotaUpdateRequest(
    data=TelemetryQuotaUpdateData(
        id=TELEMETRY_QUOTA_DATA_ID,
        type=TelemetryQuotaType.TELEMETRY_QUOTA,
        attributes=TelemetryQuotaUpdateAttributes(
            name="Example-Governance-Console-updated",
            limit=999999999999,
            notification_thresholds=[
                TelemetryQuotaNotificationThreshold(
                    threshold=75,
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
configuration.unstable_operations["update_telemetry_quota"] = True
with ApiClient(configuration) as api_client:
    api_instance = GovernanceConsoleApi(api_client)
    response = api_instance.update_telemetry_quota(quota_id=TELEMETRY_QUOTA_DATA_ID, body=body)

    print(response)
