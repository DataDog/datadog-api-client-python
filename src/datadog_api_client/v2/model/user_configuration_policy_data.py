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
    from datadog_api_client.v2.model.user_configuration_policy_attributes import UserConfigurationPolicyAttributes
    from datadog_api_client.v2.model.configuration_policy_relationships import ConfigurationPolicyRelationships
    from datadog_api_client.v2.model.user_configuration_policy_type import UserConfigurationPolicyType


class UserConfigurationPolicyData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.user_configuration_policy_attributes import UserConfigurationPolicyAttributes
        from datadog_api_client.v2.model.configuration_policy_relationships import ConfigurationPolicyRelationships
        from datadog_api_client.v2.model.user_configuration_policy_type import UserConfigurationPolicyType

        return {
            "attributes": (UserConfigurationPolicyAttributes,),
            "id": (str,),
            "relationships": (ConfigurationPolicyRelationships,),
            "type": (UserConfigurationPolicyType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: UserConfigurationPolicyAttributes,
        id: str,
        type: UserConfigurationPolicyType,
        relationships: Union[ConfigurationPolicyRelationships, UnsetType] = unset,
        **kwargs,
    ):
        """
        A configuration policy evaluated for one user.

        :param attributes: A configuration policy that applies to a user, with whether the user complies with it.
        :type attributes: UserConfigurationPolicyAttributes

        :param id: The configuration policy's unique identifier.
        :type id: str

        :param relationships: Relationships of a configuration policy.
        :type relationships: ConfigurationPolicyRelationships, optional

        :param type: Indicates that the resource is of type ``user_configuration_policies``.
        :type type: UserConfigurationPolicyType
        """
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
