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
    from datadog_api_client_status_pages.v2.model.patch_maintenance_request_data import PatchMaintenanceRequestData


class PatchMaintenanceRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.patch_maintenance_request_data import PatchMaintenanceRequestData

        return {
            "data": (PatchMaintenanceRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[PatchMaintenanceRequestData, UnsetType] = unset, **kwargs):
        """
        Request object for updating a maintenance.

        :param data: The data object for updating a maintenance.
        :type data: PatchMaintenanceRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
