"""
Get a findings notification rule returns "Successfully retrieved the notification rule" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi

# there is a valid "valid_finding_notification_rule" in the system
VALID_FINDING_NOTIFICATION_RULE_DATA_ID = environ["VALID_FINDING_NOTIFICATION_RULE_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_security_findings_notification_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.get_security_findings_notification_rule(
        notification_rule_id=VALID_FINDING_NOTIFICATION_RULE_DATA_ID,
    )

    print(response)
