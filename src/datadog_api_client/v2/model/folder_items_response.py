# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.folder_item_data import FolderItemData
    from datadog_api_client.v2.model.folder_notebook_data import FolderNotebookData
    from datadog_api_client.v2.model.folder_data import FolderData


class FolderItemsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_item_data import FolderItemData

        return {
            "data": ([FolderItemData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[Union[FolderItemData, FolderNotebookData, FolderData]], **kwargs):
        """
        Direct contents of a notebook folder.

        :param data: Visible notebooks and nested folders ordered by membership creation time from newest to oldest.
        :type data: [FolderItemData]
        """
        super().__init__(kwargs)

        self_.data = data
