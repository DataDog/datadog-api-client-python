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
    from datadog_api_client.v2.model.fleet_config_policy_v2_write_attributes import FleetConfigPolicyV2WriteAttributes
    from datadog_api_client.v2.model.fleet_config_policy_v2_resource_type import FleetConfigPolicyV2ResourceType


class FleetConfigPolicyV2Write(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_config_policy_v2_write_attributes import (
            FleetConfigPolicyV2WriteAttributes,
        )
        from datadog_api_client.v2.model.fleet_config_policy_v2_resource_type import FleetConfigPolicyV2ResourceType

        return {
            "attributes": (FleetConfigPolicyV2WriteAttributes,),
            "id": (str,),
            "type": (FleetConfigPolicyV2ResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: FleetConfigPolicyV2WriteAttributes, id: str, type: FleetConfigPolicyV2ResourceType, **kwargs
    ):
        """
        Configuration policy resource returned after create or replace.

        :param attributes: Attributes of a configuration policy returned after create or replace.
        :type attributes: FleetConfigPolicyV2WriteAttributes

        :param id: Unique identifier of the configuration policy.
        :type id: str

        :param type: The type of the configuration policy resource.
        :type type: FleetConfigPolicyV2ResourceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
