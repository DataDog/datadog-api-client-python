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
    from datadog_api_client.v2.model.folder_create_attributes import FolderCreateAttributes
    from datadog_api_client.v2.model.folder_create_relationships import FolderCreateRelationships
    from datadog_api_client.v2.model.folder_type import FolderType


class FolderCreateData(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_create_attributes import FolderCreateAttributes
        from datadog_api_client.v2.model.folder_create_relationships import FolderCreateRelationships
        from datadog_api_client.v2.model.folder_type import FolderType

        return {
            "attributes": (FolderCreateAttributes,),
            "relationships": (FolderCreateRelationships,),
            "type": (FolderType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: FolderCreateAttributes,
        type: FolderType,
        relationships: Union[FolderCreateRelationships, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for creating a notebook folder.

        :param attributes: Attributes for a new notebook folder.
        :type attributes: FolderCreateAttributes

        :param relationships: Existing notebooks and folders to add to the new folder.
        :type relationships: FolderCreateRelationships, optional

        :param type: The JSON:API resource type for notebook folders.
        :type type: FolderType
        """
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
