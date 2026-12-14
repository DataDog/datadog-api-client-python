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
    from datadog_api_client.v2.model.configuration_policy_violation_group_data import (
        ConfigurationPolicyViolationGroupData,
    )
    from datadog_api_client.v2.model.configuration_policy_violation_groups_response_meta import (
        ConfigurationPolicyViolationGroupsResponseMeta,
    )


class ConfigurationPolicyViolationGroupsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_violation_group_data import (
            ConfigurationPolicyViolationGroupData,
        )
        from datadog_api_client.v2.model.configuration_policy_violation_groups_response_meta import (
            ConfigurationPolicyViolationGroupsResponseMeta,
        )

        return {
            "data": ([ConfigurationPolicyViolationGroupData],),
            "meta": (ConfigurationPolicyViolationGroupsResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[ConfigurationPolicyViolationGroupData],
        meta: Union[ConfigurationPolicyViolationGroupsResponseMeta, UnsetType] = unset,
        **kwargs,
    ):
        """
        Response containing groups of violations of a configuration policy.

        :param data: The violation groups.
        :type data: [ConfigurationPolicyViolationGroupData]

        :param meta: Response metadata.
        :type meta: ConfigurationPolicyViolationGroupsResponseMeta, optional
        """
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
