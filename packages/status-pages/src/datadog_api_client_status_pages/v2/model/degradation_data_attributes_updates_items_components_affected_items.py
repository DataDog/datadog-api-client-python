# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_status_pages.v2.model.status_pages_component_data_attributes_status import (
        StatusPagesComponentDataAttributesStatus,
    )


class DegradationDataAttributesUpdatesItemsComponentsAffectedItems(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.status_pages_component_data_attributes_status import (
            StatusPagesComponentDataAttributesStatus,
        )

        return {
            "id": (UUID,),
            "name": (str,),
            "status": (StatusPagesComponentDataAttributesStatus,),
        }

    attribute_map = {
        "id": "id",
        "name": "name",
        "status": "status",
    }
    read_only_vars = {
        "name",
    }

    def __init__(
        self_, id: UUID, status: StatusPagesComponentDataAttributesStatus, name: Union[str, UnsetType] = unset, **kwargs
    ):
        """
        A component affected at the time of a degradation update.

        :param id: Identifier of the component affected at the time of the update.
        :type id: UUID

        :param name: The name of the component affected at the time of the update.
        :type name: str, optional

        :param status: The status of the component.
        :type status: StatusPagesComponentDataAttributesStatus
        """
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)

        self_.id = id
        self_.status = status
