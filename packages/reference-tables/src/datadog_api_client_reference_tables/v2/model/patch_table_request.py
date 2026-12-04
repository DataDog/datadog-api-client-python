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
    from datadog_api_client_reference_tables.v2.model.patch_table_request_data import PatchTableRequestData


class PatchTableRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_reference_tables.v2.model.patch_table_request_data import PatchTableRequestData

        return {
            "data": (PatchTableRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[PatchTableRequestData, UnsetType] = unset, **kwargs):
        """
        Request body for updating an existing reference table.

        :param data: The data object containing the partial table definition updates.
        :type data: PatchTableRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
