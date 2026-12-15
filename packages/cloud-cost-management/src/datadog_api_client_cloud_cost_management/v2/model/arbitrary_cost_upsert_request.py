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
    from datadog_api_client_cloud_cost_management.v2.model.arbitrary_cost_upsert_request_data import (
        ArbitraryCostUpsertRequestData,
    )


class ArbitraryCostUpsertRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.arbitrary_cost_upsert_request_data import (
            ArbitraryCostUpsertRequestData,
        )

        return {
            "data": (ArbitraryCostUpsertRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[ArbitraryCostUpsertRequestData, UnsetType] = unset, **kwargs):
        """
        The definition of ``ArbitraryCostUpsertRequest`` object.

        :param data: The definition of ``ArbitraryCostUpsertRequestData`` object.
        :type data: ArbitraryCostUpsertRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
