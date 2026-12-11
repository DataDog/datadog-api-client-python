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
    from datadog_api_client_cloud_cost_management.v2.model.gcp_usage_cost_config_patch_request_attributes import (
        GCPUsageCostConfigPatchRequestAttributes,
    )
    from datadog_api_client_cloud_cost_management.v2.model.gcp_usage_cost_config_patch_request_type import (
        GCPUsageCostConfigPatchRequestType,
    )


class GCPUsageCostConfigPatchData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.gcp_usage_cost_config_patch_request_attributes import (
            GCPUsageCostConfigPatchRequestAttributes,
        )
        from datadog_api_client_cloud_cost_management.v2.model.gcp_usage_cost_config_patch_request_type import (
            GCPUsageCostConfigPatchRequestType,
        )

        return {
            "attributes": (GCPUsageCostConfigPatchRequestAttributes,),
            "type": (GCPUsageCostConfigPatchRequestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: GCPUsageCostConfigPatchRequestAttributes, type: GCPUsageCostConfigPatchRequestType, **kwargs
    ):
        """
        Google Cloud Usage Cost config patch data.

        :param attributes: Attributes for Google Cloud Usage Cost config patch request. Send ``is_enabled`` alone to change the account status, or ``is_enabled: true`` with ``cud_metadata_config`` to update the committed use discount (CUD) metadata export. A CUD metadata update never changes the account status.
        :type attributes: GCPUsageCostConfigPatchRequestAttributes

        :param type: Type of Google Cloud Usage Cost config patch request.
        :type type: GCPUsageCostConfigPatchRequestType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
