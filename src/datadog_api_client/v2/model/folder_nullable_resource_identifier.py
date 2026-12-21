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
    from datadog_api_client.v2.model.folder_type import FolderType


class FolderNullableResourceIdentifier(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    _nullable = True

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_type import FolderType

        return {
            "id": (UUID,),
            "type": (FolderType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: UUID, type: FolderType, **kwargs):
        """
        A notebook folder resource identifier, or null when an item has no parent folder.

        :param id: The parent folder UUID.
        :type id: UUID

        :param type: The JSON:API resource type for notebook folders.
        :type type: FolderType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
