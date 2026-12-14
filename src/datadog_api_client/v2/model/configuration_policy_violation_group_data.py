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
    from datadog_api_client.v2.model.configuration_policy_violation_group_attributes import (
        ConfigurationPolicyViolationGroupAttributes,
    )
    from datadog_api_client.v2.model.configuration_policy_violation_group_type import (
        ConfigurationPolicyViolationGroupType,
    )


class ConfigurationPolicyViolationGroupData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_violation_group_attributes import (
            ConfigurationPolicyViolationGroupAttributes,
        )
        from datadog_api_client.v2.model.configuration_policy_violation_group_type import (
            ConfigurationPolicyViolationGroupType,
        )

        return {
            "attributes": (ConfigurationPolicyViolationGroupAttributes,),
            "id": (str,),
            "type": (ConfigurationPolicyViolationGroupType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ConfigurationPolicyViolationGroupAttributes,
        id: str,
        type: ConfigurationPolicyViolationGroupType,
        **kwargs,
    ):
        """
        A group of violations of a configuration policy.

        :param attributes: A group of violations of a configuration policy.
        :type attributes: ConfigurationPolicyViolationGroupAttributes

        :param id: The group key.
        :type id: str

        :param type: Indicates that the resource is of type ``configuration_policy_violation_groups``.
        :type type: ConfigurationPolicyViolationGroupType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
