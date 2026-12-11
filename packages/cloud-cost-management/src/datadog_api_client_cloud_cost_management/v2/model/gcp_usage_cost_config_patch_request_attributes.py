# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.gcp_cud_metadata_config_patch import (
        GCPCudMetadataConfigPatch,
    )


class GCPUsageCostConfigPatchRequestAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.gcp_cud_metadata_config_patch import (
            GCPCudMetadataConfigPatch,
        )

        return {
            "cud_metadata_config": (GCPCudMetadataConfigPatch,),
            "is_enabled": (bool,),
        }

    attribute_map = {
        "cud_metadata_config": "cud_metadata_config",
        "is_enabled": "is_enabled",
    }

    def __init__(
        self_, is_enabled: bool, cud_metadata_config: Union[GCPCudMetadataConfigPatch, UnsetType] = unset, **kwargs
    ):
        """
        Attributes for Google Cloud Usage Cost config patch request. Send ``is_enabled`` alone to change the account status, or ``is_enabled: true`` with ``cud_metadata_config`` to update the committed use discount (CUD) metadata export. A CUD metadata update never changes the account status.

        :param cud_metadata_config: The BigQuery table that holds the Google Cloud committed use discount (CUD) metadata export. Send ``project_id`` , ``dataset_id`` , and ``table_id`` to set the export, or an empty object to turn it off.
        :type cud_metadata_config: GCPCudMetadataConfigPatch, optional

        :param is_enabled: Whether or not the Cloud Cost Management account is enabled. Must be ``true`` when ``cud_metadata_config`` is sent. In that case, the account status doesn't change.
        :type is_enabled: bool
        """
        if cud_metadata_config is not unset:
            kwargs["cud_metadata_config"] = cud_metadata_config
        super().__init__(kwargs)

        self_.is_enabled = is_enabled
