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
    from datadog_api_client.v2.model.configuration_policy_data import ConfigurationPolicyData
    from datadog_api_client.v2.model.team_reference import TeamReference


class ConfigurationPolicyResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_data import ConfigurationPolicyData
        from datadog_api_client.v2.model.team_reference import TeamReference

        return {
            "data": (ConfigurationPolicyData,),
            "included": ([TeamReference],),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
    }

    def __init__(
        self_, data: ConfigurationPolicyData, included: Union[List[TeamReference], UnsetType] = unset, **kwargs
    ):
        """
        Response containing a single configuration policy.

        :param data: A configuration policy.
        :type data: ConfigurationPolicyData

        :param included: Related resources requested with the ``include`` query parameter.
        :type included: [TeamReference], optional
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
