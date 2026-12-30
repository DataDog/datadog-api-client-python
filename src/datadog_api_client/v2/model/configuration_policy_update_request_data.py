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
    from datadog_api_client.v2.model.configuration_policy_request_attributes import ConfigurationPolicyRequestAttributes
    from datadog_api_client.v2.model.configuration_policy_request_relationships import (
        ConfigurationPolicyRequestRelationships,
    )
    from datadog_api_client.v2.model.configuration_policy_type import ConfigurationPolicyType


class ConfigurationPolicyUpdateRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_request_attributes import (
            ConfigurationPolicyRequestAttributes,
        )
        from datadog_api_client.v2.model.configuration_policy_request_relationships import (
            ConfigurationPolicyRequestRelationships,
        )
        from datadog_api_client.v2.model.configuration_policy_type import ConfigurationPolicyType

        return {
            "attributes": (ConfigurationPolicyRequestAttributes,),
            "id": (str,),
            "relationships": (ConfigurationPolicyRequestRelationships,),
            "type": (ConfigurationPolicyType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ConfigurationPolicyRequestAttributes,
        type: ConfigurationPolicyType,
        id: Union[str, UnsetType] = unset,
        relationships: Union[ConfigurationPolicyRequestRelationships, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for replacing a configuration policy.

        :param attributes: Attributes for creating or replacing a configuration policy. Every attribute is required; ``false`` and ``0`` are valid values.
        :type attributes: ConfigurationPolicyRequestAttributes

        :param id: The configuration policy's unique identifier. When set, it must match ``policy_id`` in the path.
        :type id: str, optional

        :param relationships: Teams the configuration policy applies to. When omitted or empty, the policy applies to every team with routing rules.
        :type relationships: ConfigurationPolicyRequestRelationships, optional

        :param type: Indicates that the resource is of type ``configuration_policies``.
        :type type: ConfigurationPolicyType
        """
        if id is not unset:
            kwargs["id"] = id
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
