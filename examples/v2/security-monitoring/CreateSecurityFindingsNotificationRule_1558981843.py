"""
Create a findings notification rule with dynamic routing returns "Successfully created the notification rule" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi
from datadog_api_client.v2.model.create_finding_notification_rule_attributes import (
    CreateFindingNotificationRuleAttributes,
)
from datadog_api_client.v2.model.create_finding_notification_rule_data import CreateFindingNotificationRuleData
from datadog_api_client.v2.model.create_finding_notification_rule_request import CreateFindingNotificationRuleRequest
from datadog_api_client.v2.model.finding_notification_rule_aggregation import FindingNotificationRuleAggregation
from datadog_api_client.v2.model.finding_notification_rule_dynamic_routing import FindingNotificationRuleDynamicRouting
from datadog_api_client.v2.model.finding_notification_rule_finding_type import FindingNotificationRuleFindingType
from datadog_api_client.v2.model.finding_notification_rule_routing_mode import FindingNotificationRuleRoutingMode
from datadog_api_client.v2.model.finding_notification_rule_scope import FindingNotificationRuleScope
from datadog_api_client.v2.model.finding_notification_rule_type import FindingNotificationRuleType

body = CreateFindingNotificationRuleRequest(
    data=CreateFindingNotificationRuleData(
        attributes=CreateFindingNotificationRuleAttributes(
            aggregation=FindingNotificationRuleAggregation(
                window=0,
            ),
            enabled=True,
            name="Example-Security-Monitoring",
            routing=FindingNotificationRuleDynamicRouting(
                fallback="@slack-fallback",
                mode=FindingNotificationRuleRoutingMode.DYNAMIC,
            ),
            rule=FindingNotificationRuleScope(
                finding_types=[
                    FindingNotificationRuleFindingType.STATIC_CODE_VULNERABILITY,
                ],
                query="@risk.has_exploit_available:true @severity:critical",
            ),
        ),
        type=FindingNotificationRuleType.NOTIFICATION_RULES,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_security_findings_notification_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.create_security_findings_notification_rule(body=body)

    print(response)
