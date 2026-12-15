# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Dict, Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ContainerImageGroupAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "count": (int,),
            "name": (str,),
            "tags": ({str: (str,)},),
        }

    attribute_map = {
        "count": "count",
        "name": "name",
        "tags": "tags",
    }

    def __init__(
        self_,
        count: Union[int, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        tags: Union[Dict[str, str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for a Container Image Group.

        :param count: Number of images in the group. An image with multiple values for a grouping tag can appear
            in multiple groups. Images missing a grouping key are excluded. Summing group counts does
            not give a reliable inventory total.
        :type count: int, optional

        :param name: Name of the Container Image group.
        :type name: str, optional

        :param tags: Tags from the group name parsed in key/value format.
        :type tags: {str: (str,)}, optional
        """
        if count is not unset:
            kwargs["count"] = count
        if name is not unset:
            kwargs["name"] = name
        if tags is not unset:
            kwargs["tags"] = tags
        super().__init__(kwargs)
