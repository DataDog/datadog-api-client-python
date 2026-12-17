"""
Get a rule's hygiene action returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi

# there is a valid "rule_health" in the system
RULE_HEALTH_ATTRIBUTES_RULEID = environ["RULE_HEALTH_ATTRIBUTES_RULEID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.get_security_monitoring_rule_hygiene_action(
        rule_id=RULE_HEALTH_ATTRIBUTES_RULEID,
    )

    print(response)
