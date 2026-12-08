# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.folder_items_request import FolderItemsRequest


class FolderCreateRelationships(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_items_request import FolderItemsRequest

        return {
            "items": (FolderItemsRequest,),
        }

    attribute_map = {
        "items": "items",
    }

    def __init__(self_, items: Union[FolderItemsRequest, UnsetType] = unset, **kwargs):
        """
        Existing notebooks and folders to add to the new folder.

        :param items: Notebook and nested folder resource identifiers for a create, add, or remove operation.
        :type items: FolderItemsRequest, optional
        """
        if items is not unset:
            kwargs["items"] = items
        super().__init__(kwargs)
