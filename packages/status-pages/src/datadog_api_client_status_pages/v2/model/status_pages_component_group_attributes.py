# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_status_pages.v2.model.status_pages_component_group_attributes_components_items import (
        StatusPagesComponentGroupAttributesComponentsItems,
    )
    from datadog_api_client_status_pages.v2.model.status_pages_component_data_attributes_status import (
        StatusPagesComponentDataAttributesStatus,
    )
    from datadog_api_client_status_pages.v2.model.create_component_request_data_attributes_type import (
        CreateComponentRequestDataAttributesType,
    )


class StatusPagesComponentGroupAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.status_pages_component_group_attributes_components_items import (
            StatusPagesComponentGroupAttributesComponentsItems,
        )
        from datadog_api_client_status_pages.v2.model.status_pages_component_data_attributes_status import (
            StatusPagesComponentDataAttributesStatus,
        )
        from datadog_api_client_status_pages.v2.model.create_component_request_data_attributes_type import (
            CreateComponentRequestDataAttributesType,
        )

        return {
            "components": ([StatusPagesComponentGroupAttributesComponentsItems],),
            "created_at": (datetime,),
            "modified_at": (datetime,),
            "name": (str,),
            "position": (int,),
            "status": (StatusPagesComponentDataAttributesStatus,),
            "type": (CreateComponentRequestDataAttributesType,),
        }

    attribute_map = {
        "components": "components",
        "created_at": "created_at",
        "modified_at": "modified_at",
        "name": "name",
        "position": "position",
        "status": "status",
        "type": "type",
    }

    def __init__(
        self_,
        type: CreateComponentRequestDataAttributesType,
        components: Union[List[StatusPagesComponentGroupAttributesComponentsItems], UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        modified_at: Union[datetime, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        position: Union[int, UnsetType] = unset,
        status: Union[StatusPagesComponentDataAttributesStatus, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of a component group.

        :param components: If the component is of type ``group`` , the components within the group.
        :type components: [StatusPagesComponentGroupAttributesComponentsItems], optional

        :param created_at: Timestamp of when the component was created.
        :type created_at: datetime, optional

        :param modified_at: Timestamp of when the component was last modified.
        :type modified_at: datetime, optional

        :param name: The name of the component.
        :type name: str, optional

        :param position: The zero-indexed position of the component.
        :type position: int, optional

        :param status: The status of the component.
        :type status: StatusPagesComponentDataAttributesStatus, optional

        :param type: The type of the component.
        :type type: CreateComponentRequestDataAttributesType
        """
        if components is not unset:
            kwargs["components"] = components
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if name is not unset:
            kwargs["name"] = name
        if position is not unset:
            kwargs["position"] = position
        if status is not unset:
            kwargs["status"] = status
        super().__init__(kwargs)

        self_.type = type
