"""
Record a rule's hygiene action returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_request import (
    SecurityMonitoringRuleHygieneActionRequest,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_request_attributes import (
    SecurityMonitoringRuleHygieneActionRequestAttributes,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_request_data import (
    SecurityMonitoringRuleHygieneActionRequestData,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_resource_type import (
    SecurityMonitoringRuleHygieneActionResourceType,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_type import (
    SecurityMonitoringRuleHygieneActionType,
)

body = SecurityMonitoringRuleHygieneActionRequest(
    data=SecurityMonitoringRuleHygieneActionRequestData(
        attributes=SecurityMonitoringRuleHygieneActionRequestAttributes(
            action=SecurityMonitoringRuleHygieneActionType.NO_ACTION,
            note="Cleared by the API spec test suite.",
        ),
        type=SecurityMonitoringRuleHygieneActionResourceType.RULE_HYGIENE_ACTION,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.record_security_monitoring_rule_hygiene_action(rule_id="def-000-ijp", body=body)

    print(response)
