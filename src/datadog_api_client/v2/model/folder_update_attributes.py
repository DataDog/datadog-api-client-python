# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class FolderUpdateAttributes(ModelNormal):
    validations = {
        "description": {
            "max_length": 1000,
        },
        "name": {
            "max_length": 255,
            "min_length": 1,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "description": (str, none_type),
            "name": (str,),
        }

    attribute_map = {
        "description": "description",
        "name": "name",
    }

    def __init__(
        self_, description: Union[str, none_type, UnsetType] = unset, name: Union[str, UnsetType] = unset, **kwargs
    ):
        """
        Attributes to update on an existing notebook folder. At least one property must be provided.

        :param description: New freeform text describing the notebook folder. Set this property to null to clear it.
        :type description: str, none_type, optional

        :param name: A new display name for the notebook folder.
        :type name: str, optional
        """
        if description is not unset:
            kwargs["description"] = description
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)
