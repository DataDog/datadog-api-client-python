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
    from datadog_api_client_product_analytics.v2.model.update_connection_request_data import UpdateConnectionRequestData


class UpdateConnectionRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.update_connection_request_data import (
            UpdateConnectionRequestData,
        )

        return {
            "data": (UpdateConnectionRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[UpdateConnectionRequestData, UnsetType] = unset, **kwargs):
        """
        Request body for updating an existing data source connection by adding, modifying, or removing fields.

        :param data: The data object containing the resource identifier and attributes for updating an existing connection.
        :type data: UpdateConnectionRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
