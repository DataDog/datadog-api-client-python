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
    from datadog_api_client_network_monitoring.v2.model.list_interface_tags_response_data import (
        ListInterfaceTagsResponseData,
    )


class ListInterfaceTagsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_network_monitoring.v2.model.list_interface_tags_response_data import (
            ListInterfaceTagsResponseData,
        )

        return {
            "data": (ListInterfaceTagsResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[ListInterfaceTagsResponseData, UnsetType] = unset, **kwargs):
        """
        Response for listing interface tags.

        :param data: Response data for listing interface tags.
        :type data: ListInterfaceTagsResponseData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
