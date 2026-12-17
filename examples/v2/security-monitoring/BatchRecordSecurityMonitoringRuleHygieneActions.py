"""
Record hygiene actions for a batch of rules returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_item import (
    SecurityMonitoringRuleHygieneActionBatchItem,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request import (
    SecurityMonitoringRuleHygieneActionBatchRequest,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request_attributes import (
    SecurityMonitoringRuleHygieneActionBatchRequestAttributes,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request_data import (
    SecurityMonitoringRuleHygieneActionBatchRequestData,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request_type import (
    SecurityMonitoringRuleHygieneActionBatchRequestType,
)
from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_type import (
    SecurityMonitoringRuleHygieneActionType,
)

body = SecurityMonitoringRuleHygieneActionBatchRequest(
    data=SecurityMonitoringRuleHygieneActionBatchRequestData(
        attributes=SecurityMonitoringRuleHygieneActionBatchRequestAttributes(
            actions=[
                SecurityMonitoringRuleHygieneActionBatchItem(
                    action=SecurityMonitoringRuleHygieneActionType.NO_ACTION,
                    note="Cleared by the API spec test suite.",
                    rule_id="def-000-ijp",
                ),
            ],
        ),
        type=SecurityMonitoringRuleHygieneActionBatchRequestType.BATCH_RULE_HYGIENE_ACTION_REQUEST,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.batch_record_security_monitoring_rule_hygiene_actions(body=body)

    print(response)
