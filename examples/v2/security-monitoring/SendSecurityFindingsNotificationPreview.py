"""
Send a findings notification preview returns "Successfully sent the notification preview" response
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
from datadog_api_client.v2.model.preview_finding_notification_rule_attributes import (
    PreviewFindingNotificationRuleAttributes,
)
from datadog_api_client.v2.model.preview_finding_notification_rule_data import PreviewFindingNotificationRuleData
from datadog_api_client.v2.model.preview_finding_notification_rule_request import PreviewFindingNotificationRuleRequest

body = PreviewFindingNotificationRuleRequest(
    data=PreviewFindingNotificationRuleData(
        attributes=PreviewFindingNotificationRuleAttributes(
            aggregation=FindingNotificationRuleAggregation(
                window=86400000,
            ),
            name="Rule 1",
            routing=FindingNotificationRuleManualRouting(
                mode=FindingNotificationRuleRoutingMode.MANUAL,
                targets=[
                    "@slack-test",
                ],
            ),
            rule=FindingNotificationRuleScope(
                finding_types=[
                    FindingNotificationRuleFindingType.MISCONFIGURATION,
                ],
                query="@severity:critical env:prod",
            ),
        ),
        type=FindingNotificationRuleType.NOTIFICATION_RULES,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["send_security_findings_notification_preview"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.send_security_findings_notification_preview(body=body)

    print(response)
