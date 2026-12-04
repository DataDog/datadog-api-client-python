# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_status_pages.v2.model.patch_component_request_data_attributes import (
        PatchComponentRequestDataAttributes,
    )
    from datadog_api_client_status_pages.v2.model.status_pages_component_group_type import StatusPagesComponentGroupType


class PatchComponentRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.patch_component_request_data_attributes import (
            PatchComponentRequestDataAttributes,
        )
        from datadog_api_client_status_pages.v2.model.status_pages_component_group_type import (
            StatusPagesComponentGroupType,
        )

        return {
            "attributes": (PatchComponentRequestDataAttributes,),
            "id": (UUID,),
            "type": (StatusPagesComponentGroupType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: PatchComponentRequestDataAttributes, id: UUID, type: StatusPagesComponentGroupType, **kwargs
    ):
        """
        The data object for updating a component.

        :param attributes: The supported attributes for updating a component.
        :type attributes: PatchComponentRequestDataAttributes

        :param id: The ID of the component.
        :type id: UUID

        :param type: Components resource type.
        :type type: StatusPagesComponentGroupType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
