# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.user_configuration_policy_data import UserConfigurationPolicyData
    from datadog_api_client.v2.model.team_reference import TeamReference


class UserConfigurationPoliciesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.user_configuration_policy_data import UserConfigurationPolicyData
        from datadog_api_client.v2.model.team_reference import TeamReference

        return {
            "data": ([UserConfigurationPolicyData],),
            "included": ([TeamReference],),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
    }

    def __init__(
        self_,
        data: List[UserConfigurationPolicyData],
        included: Union[List[TeamReference], UnsetType] = unset,
        **kwargs,
    ):
        """
        Response containing the configuration policies that apply to a user.

        :param data: The configuration policies that apply to the user.
        :type data: [UserConfigurationPolicyData]

        :param included: Related resources requested with the ``include`` query parameter.
        :type included: [TeamReference], optional
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
