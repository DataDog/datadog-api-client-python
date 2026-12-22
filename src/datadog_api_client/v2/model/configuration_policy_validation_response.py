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
    from datadog_api_client.v2.model.configuration_policy_validation_response_meta import (
        ConfigurationPolicyValidationResponseMeta,
    )


class ConfigurationPolicyValidationResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_data import ConfigurationPolicyData
        from datadog_api_client.v2.model.team_reference import TeamReference
        from datadog_api_client.v2.model.configuration_policy_validation_response_meta import (
            ConfigurationPolicyValidationResponseMeta,
        )

        return {
            "data": ([ConfigurationPolicyData],),
            "included": ([TeamReference],),
            "meta": (ConfigurationPolicyValidationResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[ConfigurationPolicyData],
        meta: ConfigurationPolicyValidationResponseMeta,
        included: Union[List[TeamReference], UnsetType] = unset,
        **kwargs,
    ):
        """
        Result of validating a notification rule change.

        :param data: Enforced configuration policies the change would break. The notification rules API rejects the change with ``403`` unless the caller has the ``on_call_admin`` permission.
        :type data: [ConfigurationPolicyData]

        :param included: Related resources requested with the ``include`` query parameter.
        :type included: [TeamReference], optional

        :param meta: Suggested configuration policies the change would break. These warn but don't block.
        :type meta: ConfigurationPolicyValidationResponseMeta
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
