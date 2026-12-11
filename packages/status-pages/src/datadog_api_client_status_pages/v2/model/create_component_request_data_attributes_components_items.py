# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_status_pages.v2.model.status_pages_component_group_attributes_components_items_type import (
        StatusPagesComponentGroupAttributesComponentsItemsType,
    )


class CreateComponentRequestDataAttributesComponentsItems(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.status_pages_component_group_attributes_components_items_type import (
            StatusPagesComponentGroupAttributesComponentsItemsType,
        )

        return {
            "name": (str,),
            "position": (int,),
            "type": (StatusPagesComponentGroupAttributesComponentsItemsType,),
        }

    attribute_map = {
        "name": "name",
        "position": "position",
        "type": "type",
    }

    def __init__(
        self_, name: str, position: int, type: StatusPagesComponentGroupAttributesComponentsItemsType, **kwargs
    ):
        """
        A component to be created within a group.

        :param name: The name of the grouped component.
        :type name: str

        :param position: The zero-indexed position of the grouped component relative to the other components in the group.
        :type position: int

        :param type: The type of the component.
        :type type: StatusPagesComponentGroupAttributesComponentsItemsType
        """
        super().__init__(kwargs)

        self_.name = name
        self_.position = position
        self_.type = type
