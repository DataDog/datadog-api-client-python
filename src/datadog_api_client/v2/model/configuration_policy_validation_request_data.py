# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.configuration_policy_validation_request_attributes import (
        ConfigurationPolicyValidationRequestAttributes,
    )
    from datadog_api_client.v2.model.configuration_policy_validation_type import ConfigurationPolicyValidationType


class ConfigurationPolicyValidationRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_validation_request_attributes import (
            ConfigurationPolicyValidationRequestAttributes,
        )
        from datadog_api_client.v2.model.configuration_policy_validation_type import ConfigurationPolicyValidationType

        return {
            "attributes": (ConfigurationPolicyValidationRequestAttributes,),
            "type": (ConfigurationPolicyValidationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ConfigurationPolicyValidationRequestAttributes,
        type: ConfigurationPolicyValidationType,
        **kwargs,
    ):
        """
        Data for validating a notification rule change.

        :param attributes: The notification rule change to validate. Set ``notification_rule`` to validate a create, ``notification_rule_id`` and ``notification_rule`` to validate an update, or only ``notification_rule_id`` to validate a delete. At least one of the two is required.
        :type attributes: ConfigurationPolicyValidationRequestAttributes

        :param type: Indicates that the resource is of type ``configuration_policy_validations``.
        :type type: ConfigurationPolicyValidationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
