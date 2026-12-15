# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.folder_resource_identifier import FolderResourceIdentifier


class FolderItemParentAddRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_resource_identifier import FolderResourceIdentifier

        return {
            "data": (FolderResourceIdentifier,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: FolderResourceIdentifier, **kwargs):
        """
        Request to move a notebook or folder into a parent folder.

        :param data: A notebook folder resource identifier.
        :type data: FolderResourceIdentifier
        """
        super().__init__(kwargs)

        self_.data = data
