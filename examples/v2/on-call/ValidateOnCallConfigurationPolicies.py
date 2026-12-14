"""
Validate a notification rule change returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.on_call_api import OnCallApi
from datadog_api_client.v2.model.configuration_policy_policy_type import ConfigurationPolicyPolicyType
from datadog_api_client.v2.model.configuration_policy_validation_channel_type import (
    ConfigurationPolicyValidationChannelType,
)
from datadog_api_client.v2.model.configuration_policy_validation_notification_rule import (
    ConfigurationPolicyValidationNotificationRule,
)
from datadog_api_client.v2.model.configuration_policy_validation_request import ConfigurationPolicyValidationRequest
from datadog_api_client.v2.model.configuration_policy_validation_request_attributes import (
    ConfigurationPolicyValidationRequestAttributes,
)
from datadog_api_client.v2.model.configuration_policy_validation_request_data import (
    ConfigurationPolicyValidationRequestData,
)
from datadog_api_client.v2.model.configuration_policy_validation_type import ConfigurationPolicyValidationType
from datadog_api_client.v2.model.on_call_notification_rule_category import OnCallNotificationRuleCategory

body = ConfigurationPolicyValidationRequest(
    data=ConfigurationPolicyValidationRequestData(
        attributes=ConfigurationPolicyValidationRequestAttributes(
            notification_rule=ConfigurationPolicyValidationNotificationRule(
                category=OnCallNotificationRuleCategory.HIGH_URGENCY,
                channel_type=ConfigurationPolicyValidationChannelType.EMAIL,
                delay_minutes=15,
            ),
            notification_rule_id="1562fab3-a8c2-49e2-8f3a-28dcda2405e2",
            policy_type=ConfigurationPolicyPolicyType.NOTIFICATION_PROFILE,
        ),
        type=ConfigurationPolicyValidationType.CONFIGURATION_POLICY_VALIDATIONS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["validate_on_call_configuration_policies"] = True
with ApiClient(configuration) as api_client:
    api_instance = OnCallApi(api_client)
    response = api_instance.validate_on_call_configuration_policies(body=body)

    print(response)
