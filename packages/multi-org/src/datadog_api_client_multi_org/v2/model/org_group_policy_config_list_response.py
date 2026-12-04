# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_multi_org.v2.model.org_group_policy_config_data import OrgGroupPolicyConfigData


class OrgGroupPolicyConfigListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_multi_org.v2.model.org_group_policy_config_data import OrgGroupPolicyConfigData

        return {
            "data": ([OrgGroupPolicyConfigData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[OrgGroupPolicyConfigData], **kwargs):
        """
        Response containing a list of org group policy configs.

        :param data: An array of org group policy configs.
        :type data: [OrgGroupPolicyConfigData]
        """
        super().__init__(kwargs)

        self_.data = data
