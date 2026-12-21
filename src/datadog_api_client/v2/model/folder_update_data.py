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
    from datadog_api_client.v2.model.folder_update_attributes import FolderUpdateAttributes
    from datadog_api_client.v2.model.folder_type import FolderType


class FolderUpdateData(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_update_attributes import FolderUpdateAttributes
        from datadog_api_client.v2.model.folder_type import FolderType

        return {
            "attributes": (FolderUpdateAttributes,),
            "id": (UUID,),
            "type": (FolderType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: FolderUpdateAttributes, id: UUID, type: FolderType, **kwargs):
        """
        Data for updating a notebook folder.

        :param attributes: Attributes to update on an existing notebook folder. At least one property must be provided.
        :type attributes: FolderUpdateAttributes

        :param id: The notebook folder UUID. This must match the UUID in the request path.
        :type id: UUID

        :param type: The JSON:API resource type for notebook folders.
        :type type: FolderType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
