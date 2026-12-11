# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.folder_detail_data import FolderDetailData
    from datadog_api_client.v2.model.folder_item_data import FolderItemData
    from datadog_api_client.v2.model.folder_notebook_data import FolderNotebookData
    from datadog_api_client.v2.model.folder_data import FolderData


class FolderDetailResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_detail_data import FolderDetailData
        from datadog_api_client.v2.model.folder_item_data import FolderItemData

        return {
            "data": (FolderDetailData,),
            "included": ([FolderItemData],),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
    }

    def __init__(
        self_,
        data: FolderDetailData,
        included: Union[List[Union[FolderItemData, FolderNotebookData, FolderData]], UnsetType] = unset,
        **kwargs,
    ):
        """
        A notebook folder response with optional included direct contents.

        :param data: A notebook folder resource with direct-content relationship linkage.
        :type data: FolderDetailData

        :param included: Visible notebooks and nested folders ordered by membership creation time from newest to oldest.
        :type included: [FolderItemData], optional
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
