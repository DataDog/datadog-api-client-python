"""
Update a findings notification rule returns "Successfully updated the notification rule" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi
from datadog_api_client.v2.model.finding_notification_rule_aggregation import FindingNotificationRuleAggregation
from datadog_api_client.v2.model.finding_notification_rule_finding_type import FindingNotificationRuleFindingType
from datadog_api_client.v2.model.finding_notification_rule_manual_routing import FindingNotificationRuleManualRouting
from datadog_api_client.v2.model.finding_notification_rule_routing_mode import FindingNotificationRuleRoutingMode
from datadog_api_client.v2.model.finding_notification_rule_scope import FindingNotificationRuleScope
from datadog_api_client.v2.model.finding_notification_rule_type import FindingNotificationRuleType
from datadog_api_client.v2.model.update_finding_notification_rule_attributes import (
    UpdateFindingNotificationRuleAttributes,
)
from datadog_api_client.v2.model.update_finding_notification_rule_data import UpdateFindingNotificationRuleData
from datadog_api_client.v2.model.update_finding_notification_rule_request import UpdateFindingNotificationRuleRequest

# there is a valid "valid_finding_notification_rule" in the system
VALID_FINDING_NOTIFICATION_RULE_DATA_ID = environ["VALID_FINDING_NOTIFICATION_RULE_DATA_ID"]

body = UpdateFindingNotificationRuleRequest(
    data=UpdateFindingNotificationRuleData(
        attributes=UpdateFindingNotificationRuleAttributes(
            aggregation=FindingNotificationRuleAggregation(
                window=0,
            ),
            enabled=False,
            name="Example-Security-Monitoring",
            routing=FindingNotificationRuleManualRouting(
                mode=FindingNotificationRuleRoutingMode.MANUAL,
                targets=[
                    "@email@email.com",
                ],
            ),
            rule=FindingNotificationRuleScope(
                finding_types=[
                    FindingNotificationRuleFindingType.MISCONFIGURATION,
                ],
                query="env:staging",
            ),
        ),
        id=VALID_FINDING_NOTIFICATION_RULE_DATA_ID,
        type=FindingNotificationRuleType.NOTIFICATION_RULES,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_security_findings_notification_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.update_security_findings_notification_rule(
        notification_rule_id=VALID_FINDING_NOTIFICATION_RULE_DATA_ID, body=body
    )

    print(response)
