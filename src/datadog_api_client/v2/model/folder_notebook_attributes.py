# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.folder_author import FolderAuthor


class FolderNotebookAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_author import FolderAuthor

        return {
            "author": (FolderAuthor,),
            "modified_at": (datetime, none_type),
            "notebook_type": (str, none_type),
            "tags": ([str],),
            "title": (str, none_type),
        }

    attribute_map = {
        "author": "author",
        "modified_at": "modified_at",
        "notebook_type": "notebook_type",
        "tags": "tags",
        "title": "title",
    }

    def __init__(
        self_,
        author: Union[FolderAuthor, none_type],
        modified_at: Union[datetime, none_type],
        notebook_type: Union[str, none_type],
        tags: Union[List[str], none_type],
        title: Union[str, none_type],
        **kwargs,
    ):
        """
        Public notebook metadata returned when listing or including direct folder contents.

        :param author: The user who created the notebook folder.
        :type author: FolderAuthor, none_type

        :param modified_at: The notebook's last modification time, when available.
        :type modified_at: datetime, none_type

        :param notebook_type: The notebook type.
        :type notebook_type: str, none_type

        :param tags: Tags associated with a notebook in a folder.
        :type tags: [str], none_type

        :param title: The notebook title, when visible.
        :type title: str, none_type
        """
        super().__init__(kwargs)

        self_.author = author
        self_.modified_at = modified_at
        self_.notebook_type = notebook_type
        self_.tags = tags
        self_.title = title
