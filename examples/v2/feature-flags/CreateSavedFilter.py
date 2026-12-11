"""
Create a saved filter returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.feature_flags_api import FeatureFlagsApi
from datadog_api_client.v2.model.create_saved_filter_attributes import CreateSavedFilterAttributes
from datadog_api_client.v2.model.create_saved_filter_data import CreateSavedFilterData
from datadog_api_client.v2.model.create_saved_filter_request import CreateSavedFilterRequest
from datadog_api_client.v2.model.saved_filter_condition_operator import SavedFilterConditionOperator
from datadog_api_client.v2.model.saved_filter_condition_request import SavedFilterConditionRequest
from datadog_api_client.v2.model.saved_filter_creation_type import SavedFilterCreationType
from datadog_api_client.v2.model.saved_filter_data_type import SavedFilterDataType
from datadog_api_client.v2.model.saved_filter_targeting_rule_request import SavedFilterTargetingRuleRequest

body = CreateSavedFilterRequest(
    data=CreateSavedFilterData(
        type=SavedFilterDataType.SAVED_FILTERS,
        attributes=CreateSavedFilterAttributes(
            name="Early access users",
            description="Users selected by email address or organization ID.",
            creation_type=SavedFilterCreationType.RULES,
            targeting_rules=[
                SavedFilterTargetingRuleRequest(
                    conditions=[
                        SavedFilterConditionRequest(
                            operator=SavedFilterConditionOperator.ONE_OF,
                            attribute="user_id",
                            value=[
                                "test-user-1",
                                "test-user-2",
                            ],
                        ),
                    ],
                ),
            ],
            migration_metadata=dict([("provider", "launchdarkly"), ("segment_key", "early-access-users")]),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = FeatureFlagsApi(api_client)
    response = api_instance.create_saved_filter(body=body)

    print(response)
