"""
Reset a signal grouping strategy configuration returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi

# there is a valid "signal_grouping_strategy_configuration" in the system
SIGNAL_GROUPING_STRATEGY_CONFIGURATION_DATA_ATTRIBUTES_VERSION = environ[
    "SIGNAL_GROUPING_STRATEGY_CONFIGURATION_DATA_ATTRIBUTES_VERSION"
]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["delete_signal_grouping_strategy_configuration"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    api_instance.delete_signal_grouping_strategy_configuration(
        strategy_id="repeated_detection",
        version=int(SIGNAL_GROUPING_STRATEGY_CONFIGURATION_DATA_ATTRIBUTES_VERSION),
    )
