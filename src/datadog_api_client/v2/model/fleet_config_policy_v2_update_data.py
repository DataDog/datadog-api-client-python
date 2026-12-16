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
    from datadog_api_client.v2.model.fleet_config_policy_v2_update_attributes import FleetConfigPolicyV2UpdateAttributes
    from datadog_api_client.v2.model.fleet_config_policy_v2_resource_type import FleetConfigPolicyV2ResourceType


class FleetConfigPolicyV2UpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_config_policy_v2_update_attributes import (
            FleetConfigPolicyV2UpdateAttributes,
        )
        from datadog_api_client.v2.model.fleet_config_policy_v2_resource_type import FleetConfigPolicyV2ResourceType

        return {
            "attributes": (FleetConfigPolicyV2UpdateAttributes,),
            "id": (str,),
            "type": (FleetConfigPolicyV2ResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: FleetConfigPolicyV2UpdateAttributes,
        type: FleetConfigPolicyV2ResourceType,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Configuration policy payload for a replace request.

        :param attributes: Full set of mutable attributes for replacing a configuration policy. Omitted optional fields
            reset to their defaults.
        :type attributes: FleetConfigPolicyV2UpdateAttributes

        :param id: Optional policy ID. If supplied, it must match the path ``id`` or the server returns ``400``.
        :type id: str, optional

        :param type: The type of the configuration policy resource.
        :type type: FleetConfigPolicyV2ResourceType
        """
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
