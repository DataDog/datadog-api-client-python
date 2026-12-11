# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_multi_org.v2.model.org_group_policy_override_update_data import (
        OrgGroupPolicyOverrideUpdateData,
    )


class OrgGroupPolicyOverrideUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_multi_org.v2.model.org_group_policy_override_update_data import (
            OrgGroupPolicyOverrideUpdateData,
        )

        return {
            "data": (OrgGroupPolicyOverrideUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: OrgGroupPolicyOverrideUpdateData, **kwargs):
        """
        Request to update an org group policy override.

        :param data: Data for updating a policy override.
        :type data: OrgGroupPolicyOverrideUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
