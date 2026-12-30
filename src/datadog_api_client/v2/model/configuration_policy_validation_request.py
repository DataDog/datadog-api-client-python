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
    from datadog_api_client.v2.model.configuration_policy_validation_request_data import (
        ConfigurationPolicyValidationRequestData,
    )


class ConfigurationPolicyValidationRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_validation_request_data import (
            ConfigurationPolicyValidationRequestData,
        )

        return {
            "data": (ConfigurationPolicyValidationRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ConfigurationPolicyValidationRequestData, **kwargs):
        """
        Request to validate a change to the caller's notification rules against configuration policies.

        :param data: Data for validating a notification rule change.
        :type data: ConfigurationPolicyValidationRequestData
        """
        super().__init__(kwargs)

        self_.data = data
