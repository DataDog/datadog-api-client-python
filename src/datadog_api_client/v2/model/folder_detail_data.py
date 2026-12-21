# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.folder_attributes import FolderAttributes
    from datadog_api_client.v2.model.folder_relationships import FolderRelationships
    from datadog_api_client.v2.model.folder_type import FolderType


class FolderDetailData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_attributes import FolderAttributes
        from datadog_api_client.v2.model.folder_relationships import FolderRelationships
        from datadog_api_client.v2.model.folder_type import FolderType

        return {
            "attributes": (FolderAttributes,),
            "id": (UUID,),
            "relationships": (FolderRelationships,),
            "type": (FolderType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_, attributes: FolderAttributes, id: UUID, relationships: FolderRelationships, type: FolderType, **kwargs
    ):
        """
        A notebook folder resource with direct-content relationship linkage.

        :param attributes: Notebook folder metadata.
        :type attributes: FolderAttributes

        :param id: The notebook folder UUID.
        :type id: UUID

        :param relationships: Relationships from a notebook folder to its direct contents.
        :type relationships: FolderRelationships

        :param type: The JSON:API resource type for notebook folders.
        :type type: FolderType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.relationships = relationships
        self_.type = type
