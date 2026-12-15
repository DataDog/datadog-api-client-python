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
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.folder_author import FolderAuthor
    from datadog_api_client.v2.model.folder_breadcrumb import FolderBreadcrumb
    from datadog_api_client.v2.model.folder_query import FolderQuery


class FolderAttributes(ModelNormal):
    validations = {
        "description": {
            "max_length": 1000,
        },
        "folder_count": {
            "inclusive_minimum": 0,
        },
        "name": {
            "max_length": 255,
        },
        "notebook_count": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_author import FolderAuthor
        from datadog_api_client.v2.model.folder_breadcrumb import FolderBreadcrumb
        from datadog_api_client.v2.model.folder_query import FolderQuery

        return {
            "author": (FolderAuthor,),
            "author_id": (UUID,),
            "breadcrumbs": ([FolderBreadcrumb],),
            "created_at": (datetime,),
            "description": (str, none_type),
            "folder_count": (int,),
            "is_favorited": (bool,),
            "modified_at": (datetime,),
            "name": (str,),
            "notebook_count": (int, none_type),
            "query": (FolderQuery,),
            "root_folder_id": (UUID, none_type),
        }

    attribute_map = {
        "author": "author",
        "author_id": "author_id",
        "breadcrumbs": "breadcrumbs",
        "created_at": "created_at",
        "description": "description",
        "folder_count": "folder_count",
        "is_favorited": "is_favorited",
        "modified_at": "modified_at",
        "name": "name",
        "notebook_count": "notebook_count",
        "query": "query",
        "root_folder_id": "root_folder_id",
    }

    def __init__(
        self_,
        author: Union[FolderAuthor, none_type],
        author_id: UUID,
        breadcrumbs: List[FolderBreadcrumb],
        created_at: datetime,
        description: Union[str, none_type],
        folder_count: int,
        is_favorited: bool,
        modified_at: datetime,
        name: str,
        notebook_count: Union[int, none_type],
        query: Union[FolderQuery, none_type],
        root_folder_id: Union[UUID, none_type],
        **kwargs,
    ):
        """
        Notebook folder metadata.

        :param author: The user who created the notebook folder.
        :type author: FolderAuthor, none_type

        :param author_id: The UUID of the user who created the notebook folder.
        :type author_id: UUID

        :param breadcrumbs: Notebook folder ancestors ordered from the root folder to the immediate parent.
        :type breadcrumbs: [FolderBreadcrumb]

        :param created_at: The notebook folder creation time.
        :type created_at: datetime

        :param description: Optional freeform text describing the notebook folder.
        :type description: str, none_type

        :param folder_count: The number of active nested notebook folders.
        :type folder_count: int

        :param is_favorited: Whether the requesting user has favorited the notebook folder.
        :type is_favorited: bool

        :param modified_at: The notebook folder last modification time.
        :type modified_at: datetime

        :param name: The notebook folder display name.
        :type name: str

        :param notebook_count: The number of notebooks visible to the requesting user. Mutation responses can return null when the
            operation does not hydrate authorization-aware counts.
        :type notebook_count: int, none_type

        :param query: A saved query associated with a notebook folder.
        :type query: FolderQuery, none_type

        :param root_folder_id: The root ancestor UUID, or null when this notebook folder is a root.
        :type root_folder_id: UUID, none_type
        """
        super().__init__(kwargs)

        self_.author = author
        self_.author_id = author_id
        self_.breadcrumbs = breadcrumbs
        self_.created_at = created_at
        self_.description = description
        self_.folder_count = folder_count
        self_.is_favorited = is_favorited
        self_.modified_at = modified_at
        self_.name = name
        self_.notebook_count = notebook_count
        self_.query = query
        self_.root_folder_id = root_folder_id
