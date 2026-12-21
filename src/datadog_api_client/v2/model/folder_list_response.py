# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.folder_data import FolderData
    from datadog_api_client.v2.model.folder_list_meta import FolderListMeta


class FolderListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_data import FolderData
        from datadog_api_client.v2.model.folder_list_meta import FolderListMeta

        return {
            "data": ([FolderData],),
            "meta": (FolderListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: List[FolderData], meta: FolderListMeta, **kwargs):
        """
        A paginated notebook folder list.

        :param data: Notebook folders on the requested page.
        :type data: [FolderData]

        :param meta: Metadata for a notebook folder list.
        :type meta: FolderListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
