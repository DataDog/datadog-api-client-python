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
    from datadog_api_client.v2.model.folder_notebook_type import FolderNotebookType


class FolderNotebookResourceIdentifier(ModelNormal):
    validations = {
        "id": {},
        "type": {
            "max_length": 9,
            "min_length": 9,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.folder_notebook_type import FolderNotebookType

        return {
            "id": (str,),
            "type": (FolderNotebookType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: FolderNotebookType, **kwargs):
        """
        A notebook resource identifier.

        :param id: The notebook ID.
        :type id: str

        :param type: The JSON:API resource type for notebooks.
        :type type: FolderNotebookType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
