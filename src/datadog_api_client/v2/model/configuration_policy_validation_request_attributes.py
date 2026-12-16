# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.configuration_policy_validation_notification_rule import (
        ConfigurationPolicyValidationNotificationRule,
    )
    from datadog_api_client.v2.model.configuration_policy_policy_type import ConfigurationPolicyPolicyType


class ConfigurationPolicyValidationRequestAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_validation_notification_rule import (
            ConfigurationPolicyValidationNotificationRule,
        )
        from datadog_api_client.v2.model.configuration_policy_policy_type import ConfigurationPolicyPolicyType

        return {
            "notification_rule": (ConfigurationPolicyValidationNotificationRule,),
            "notification_rule_id": (str,),
            "policy_type": (ConfigurationPolicyPolicyType,),
        }

    attribute_map = {
        "notification_rule": "notification_rule",
        "notification_rule_id": "notification_rule_id",
        "policy_type": "policy_type",
    }

    def __init__(
        self_,
        policy_type: ConfigurationPolicyPolicyType,
        notification_rule: Union[ConfigurationPolicyValidationNotificationRule, UnsetType] = unset,
        notification_rule_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The notification rule change to validate. Set ``notification_rule`` to validate a create, ``notification_rule_id`` and ``notification_rule`` to validate an update, or only ``notification_rule_id`` to validate a delete. At least one of the two is required.

        :param notification_rule: The notification rule being created or updated, using the fields of the notification rules API.
        :type notification_rule: ConfigurationPolicyValidationNotificationRule, optional

        :param notification_rule_id: The ID of the caller's notification rule being updated or deleted.
        :type notification_rule_id: str, optional

        :param policy_type: The kind of requirement the configuration policy enforces. ``notification_profile`` checks responders' notification rules.
        :type policy_type: ConfigurationPolicyPolicyType
        """
        if notification_rule is not unset:
            kwargs["notification_rule"] = notification_rule
        if notification_rule_id is not unset:
            kwargs["notification_rule_id"] = notification_rule_id
        super().__init__(kwargs)

        self_.policy_type = policy_type
