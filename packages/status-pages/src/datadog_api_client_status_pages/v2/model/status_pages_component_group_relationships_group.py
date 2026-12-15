# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client_status_pages.v2.model.status_pages_component_group_relationships_group_data import (
        StatusPagesComponentGroupRelationshipsGroupData,
    )


class StatusPagesComponentGroupRelationshipsGroup(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.status_pages_component_group_relationships_group_data import (
            StatusPagesComponentGroupRelationshipsGroupData,
        )

        return {
            "data": (StatusPagesComponentGroupRelationshipsGroupData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[StatusPagesComponentGroupRelationshipsGroupData, none_type], **kwargs):
        """
        The group the component group belongs to.

        :param data: The data object identifying the parent group of a component group.
        :type data: StatusPagesComponentGroupRelationshipsGroupData, none_type
        """
        super().__init__(kwargs)

        self_.data = data
