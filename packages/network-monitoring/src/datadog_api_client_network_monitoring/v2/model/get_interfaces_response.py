# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_network_monitoring.v2.model.get_interfaces_data import GetInterfacesData


class GetInterfacesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_network_monitoring.v2.model.get_interfaces_data import GetInterfacesData

        return {
            "data": ([GetInterfacesData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[List[GetInterfacesData], UnsetType] = unset, **kwargs):
        """
        The ``GetInterfaces`` operation's response.

        :param data: Get Interfaces response
        :type data: [GetInterfacesData], optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
