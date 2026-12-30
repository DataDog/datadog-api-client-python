# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.configuration_policy_data import ConfigurationPolicyData


class ConfigurationPolicyValidationResponseMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_data import ConfigurationPolicyData

        return {
            "unenforced_policies": ([ConfigurationPolicyData],),
        }

    attribute_map = {
        "unenforced_policies": "unenforced_policies",
    }

    def __init__(self_, unenforced_policies: List[ConfigurationPolicyData], **kwargs):
        """
        Suggested configuration policies the change would break. These warn but don't block.

        :param unenforced_policies: Configuration policies with ``enforced: false`` that the change would break.
        :type unenforced_policies: [ConfigurationPolicyData]
        """
        super().__init__(kwargs)

        self_.unenforced_policies = unenforced_policies
