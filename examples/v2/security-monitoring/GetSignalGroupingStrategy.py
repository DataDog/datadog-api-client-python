"""
Get a signal grouping strategy returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi

# there is a valid "signal_grouping_strategy" in the system
SIGNAL_GROUPING_STRATEGY_DATA_ID = environ["SIGNAL_GROUPING_STRATEGY_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_signal_grouping_strategy"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.get_signal_grouping_strategy(
        strategy_id=SIGNAL_GROUPING_STRATEGY_DATA_ID,
    )

    print(response)
