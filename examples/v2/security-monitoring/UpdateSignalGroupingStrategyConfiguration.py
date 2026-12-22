"""
Update a signal grouping strategy configuration returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi
from datadog_api_client.v2.model.signal_grouping_json_object import SignalGroupingJSONObject
from datadog_api_client.v2.model.signal_grouping_strategies_configuration_type import (
    SignalGroupingStrategiesConfigurationType,
)
from datadog_api_client.v2.model.signal_grouping_strategy_configuration_update_attributes import (
    SignalGroupingStrategyConfigurationUpdateAttributes,
)
from datadog_api_client.v2.model.signal_grouping_strategy_configuration_update_data import (
    SignalGroupingStrategyConfigurationUpdateData,
)
from datadog_api_client.v2.model.signal_grouping_strategy_configuration_update_request import (
    SignalGroupingStrategyConfigurationUpdateRequest,
)

body = SignalGroupingStrategyConfigurationUpdateRequest(
    data=SignalGroupingStrategyConfigurationUpdateData(
        id="repeated_detection",
        type=SignalGroupingStrategiesConfigurationType.SIGNAL_GROUPING_STRATEGIES_CONFIGURATION,
        attributes=SignalGroupingStrategyConfigurationUpdateAttributes(
            values=SignalGroupingJSONObject([("lookback", "86400")]),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_signal_grouping_strategy_configuration"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.update_signal_grouping_strategy_configuration(strategy_id="repeated_detection", body=body)

    print(response)
