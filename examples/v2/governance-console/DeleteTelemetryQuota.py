"""
Delete a telemetry quota returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.governance_console_api import GovernanceConsoleApi

# there is a valid "telemetry_quota" in the system
TELEMETRY_QUOTA_DATA_ID = environ["TELEMETRY_QUOTA_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["delete_telemetry_quota"] = True
with ApiClient(configuration) as api_client:
    api_instance = GovernanceConsoleApi(api_client)
    api_instance.delete_telemetry_quota(
        quota_id=TELEMETRY_QUOTA_DATA_ID,
    )
