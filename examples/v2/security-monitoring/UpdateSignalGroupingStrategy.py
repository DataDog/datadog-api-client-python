"""
Update a user-defined signal grouping strategy returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi
from datadog_api_client.v2.model.signal_grouping_related_signals import SignalGroupingRelatedSignals
from datadog_api_client.v2.model.signal_grouping_signal_selection import SignalGroupingSignalSelection
from datadog_api_client.v2.model.signal_grouping_strategies_type import SignalGroupingStrategiesType
from datadog_api_client.v2.model.signal_grouping_strategy_spec import SignalGroupingStrategySpec
from datadog_api_client.v2.model.signal_grouping_strategy_spec_key_part import SignalGroupingStrategySpecKeyPart
from datadog_api_client.v2.model.signal_grouping_strategy_update_attributes import (
    SignalGroupingStrategyUpdateAttributes,
)
from datadog_api_client.v2.model.signal_grouping_strategy_update_data import SignalGroupingStrategyUpdateData
from datadog_api_client.v2.model.signal_grouping_strategy_update_request import SignalGroupingStrategyUpdateRequest
from datadog_api_client.v2.model.signal_grouping_user_defined_strategy_type import SignalGroupingUserDefinedStrategyType

# there is a valid "signal_grouping_strategy" in the system
SIGNAL_GROUPING_STRATEGY_DATA_ATTRIBUTES_VERSION = environ["SIGNAL_GROUPING_STRATEGY_DATA_ATTRIBUTES_VERSION"]
SIGNAL_GROUPING_STRATEGY_DATA_ID = environ["SIGNAL_GROUPING_STRATEGY_DATA_ID"]

body = SignalGroupingStrategyUpdateRequest(
    data=SignalGroupingStrategyUpdateData(
        attributes=SignalGroupingStrategyUpdateAttributes(
            description="Groups security signals about the same user.",
            name="Example-Security-Monitoring",
            spec=SignalGroupingStrategySpec(
                condition="user",
                key_parts=[
                    SignalGroupingStrategySpecKeyPart(
                        name="user",
                        source_attributes=[
                            "@usr.id",
                        ],
                    ),
                ],
                related=SignalGroupingRelatedSignals(
                    lookback=86400,
                    query="*",
                ),
                triggering=SignalGroupingSignalSelection(
                    query="@workflow.rule.type:log_detection",
                ),
            ),
            strategy_type=SignalGroupingUserDefinedStrategyType.USER_DEFINED,
            version=int(SIGNAL_GROUPING_STRATEGY_DATA_ATTRIBUTES_VERSION),
        ),
        id=SIGNAL_GROUPING_STRATEGY_DATA_ID,
        type=SignalGroupingStrategiesType.SIGNAL_GROUPING_STRATEGIES,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_signal_grouping_strategy"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.update_signal_grouping_strategy(strategy_id=SIGNAL_GROUPING_STRATEGY_DATA_ID, body=body)

    print(response)
