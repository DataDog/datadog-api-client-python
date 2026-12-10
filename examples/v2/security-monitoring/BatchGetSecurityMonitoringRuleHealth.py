"""
Get the health of a batch of rules returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi
from datadog_api_client.v2.model.security_monitoring_rule_health_batch_get_request import (
    SecurityMonitoringRuleHealthBatchGetRequest,
)
from datadog_api_client.v2.model.security_monitoring_rule_health_batch_get_request_attributes import (
    SecurityMonitoringRuleHealthBatchGetRequestAttributes,
)
from datadog_api_client.v2.model.security_monitoring_rule_health_batch_get_request_data import (
    SecurityMonitoringRuleHealthBatchGetRequestData,
)
from datadog_api_client.v2.model.security_monitoring_rule_health_batch_get_request_type import (
    SecurityMonitoringRuleHealthBatchGetRequestType,
)

# there is a valid "rule_health" in the system
RULE_HEALTH_ATTRIBUTES_RULEID = environ["RULE_HEALTH_ATTRIBUTES_RULEID"]

body = SecurityMonitoringRuleHealthBatchGetRequest(
    data=SecurityMonitoringRuleHealthBatchGetRequestData(
        attributes=SecurityMonitoringRuleHealthBatchGetRequestAttributes(
            rule_ids=[
                RULE_HEALTH_ATTRIBUTES_RULEID,
            ],
        ),
        type=SecurityMonitoringRuleHealthBatchGetRequestType.BATCH_GET_RULE_HEALTH_REQUEST,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.batch_get_security_monitoring_rule_health(body=body)

    print(response)
