# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.folder_nullable_resource_identifier import FolderNullableResourceIdentifier


class FolderItemParentRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_nullable_resource_identifier import FolderNullableResourceIdentifier

        return {
            "data": (FolderNullableResourceIdentifier,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[FolderNullableResourceIdentifier, none_type], **kwargs):
        """
        Request to move, file, or detach a notebook or folder by updating its parent relationship.

        :param data: A notebook folder resource identifier, or null when an item has no parent folder.
        :type data: FolderNullableResourceIdentifier, none_type
        """
        super().__init__(kwargs)

        self_.data = data
